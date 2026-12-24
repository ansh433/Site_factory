"""Measure colour and typography the way the eye sees them.

Colours are ranked by how much of the screen they fill, not by how many elements use them,
so a tiny mockup with 40 purple boxes cannot outrank the brand colour. Text styles are
grouped from every visible text on the page, not from the first <p> found.
"""

from collections import Counter, defaultdict

from playwright.sync_api import Page

MAX_SURFACES = 14
MAX_TEXT_STYLES = 26
MAX_BUTTON_STYLES = 10
VIVID_SPREAD = 40  # difference between the strongest and weakest of r, g, b; greys are near 0

# What is visible at each point of a grid over the current screen: a colour, a gradient or media.
SAMPLE_SCREEN_JS = r"""
() => {
  const STEP = 13;
  const seen = {};
  // A dot pattern or soft sheen drawn at 7% opacity is texture, not the colour of the surface.
  const isFaint = (gradient) => {
    const stops = gradient.match(/rgba?\([^)]+\)|color\([^)]+\)|oklab\([^)]+\)/g) || [];
    return stops.length > 0 && stops.every(stop => {
      const alpha = stop.includes('/') ? parseFloat(stop.split('/')[1]) : stop.startsWith('rgba') ? parseFloat(stop.split(',')[3]) : 1;
      return alpha < 0.3;
    });
  };
  const add = (key) => { seen[key] = (seen[key] || 0) + 1; };
  for (let y = STEP / 2; y < innerHeight; y += STEP) {
    for (let x = STEP / 2; x < innerWidth; x += STEP) {
      let found = 'rgb(255, 255, 255)';
      for (const el of document.elementsFromPoint(x, y)) {
        if (el.closest('img, video, canvas, iframe, svg')) { found = 'media'; break; }
        const s = getComputedStyle(el);
        if (s.backgroundImage.includes('url(')) { found = 'media'; break; }
        if (s.backgroundImage.includes('gradient') && !isFaint(s.backgroundImage)) { found = 'gradient: ' + s.backgroundImage.slice(0, 220); break; }
        const parts = s.backgroundColor.match(/[\d.]+/g) || [];
        const alpha = parts.length > 3 ? parseFloat(parts[3]) : 1;
        if (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && alpha > 0.85) { found = s.backgroundColor; break; }
      }
      add(found);
    }
  }
  return seen;
}
"""

MEASURE_DESIGN_JS = r"""
() => {
  const visible = (el) => {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    return b.width > 1 && b.height > 1 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const sectionOf = (el) => Number(el.closest('[data-factory-section]')?.dataset.factorySection || 0);
  const family = (s) => s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
  const all = [...document.querySelectorAll('body *')].filter(visible);

  const texts = all.map(el => {
    const text = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').trim();
    if (!text) return null;
    const s = getComputedStyle(el), size = parseFloat(s.fontSize);
    if (size < 1) return null;
    return { chars: text.length, tag: el.tagName.toLowerCase(), section: sectionOf(el), color: s.color,
      style: { family: family(s), size_px: +size.toFixed(2), weight: s.fontWeight,
        line_height: s.lineHeight === 'normal' ? 'normal' : +(parseFloat(s.lineHeight) / size).toFixed(3),
        tracking_em: s.letterSpacing === 'normal' ? 0 : +(parseFloat(s.letterSpacing) / size).toFixed(4),
        case: s.textTransform, italic: s.fontStyle === 'italic' } };
  }).filter(Boolean);

  const buttons = all.filter(el => el.matches('button, [role=button], input[type=submit], a')).map(el => {
    const s = getComputedStyle(el), b = el.getBoundingClientRect();
    const filled = s.backgroundColor !== 'rgba(0, 0, 0, 0)' || s.backgroundImage.includes('gradient');
    const outlined = parseFloat(s.borderTopWidth) > 0 && !/, 0\)$/.test(s.borderTopColor);
    if ((!filled && !outlined) || b.height < 24 || b.height > 90) return null;
    return { area: b.width * b.height, section: sectionOf(el), style: {
      background: s.backgroundImage.includes('gradient') ? s.backgroundImage.slice(0, 160) : s.backgroundColor,
      text: s.color, border: outlined ? `${s.borderTopWidth} ${s.borderTopStyle} ${s.borderTopColor}` : 'none',
      radius: s.borderRadius.replace(/[\d.]+e\+\d+px/g, '999px'), height_px: Math.round(b.height), padding: s.padding,
      font: `${s.fontWeight} ${s.fontSize}`, shadow: s.boxShadow } };
  }).filter(Boolean);

  // Where each font file comes from tells the builder whether it is free to use.
  const sources = {};
  for (const sheet of document.styleSheets) {
    let rules; try { rules = sheet.cssRules; } catch { rules = []; }
    const href = sheet.href || '';
    for (const rule of rules) if (rule instanceof CSSFontFaceRule) {
      const name = rule.style.getPropertyValue('font-family').replace(/["']/g, '').trim();
      sources[name] = href + ' ' + rule.style.getPropertyValue('src').slice(0, 200);
    }
  }
  const links = [...document.querySelectorAll('link[href]')].map(l => l.href).filter(h => /fonts\.googleapis|fontshare|typekit/.test(h));

  const rootVariables = {};
  for (const sheet of document.styleSheets) {
    let rules; try { rules = sheet.cssRules; } catch { continue; }
    for (const rule of rules) if (rule.selectorText === ':root' && rule.style)
      for (const name of rule.style) if (name.startsWith('--')) rootVariables[name] = rule.style.getPropertyValue(name).trim();
  }
  const count = (values) => {
    const totals = {};
    for (const v of values) if (v && v !== 'none' && v !== '0px') totals[v] = (totals[v] || 0) + 1;
    return Object.entries(totals).sort((a, b) => b[1] - a[1]).slice(0, 10).map(([value, uses]) => ({ value, uses }));
  };
  return {
    texts, buttons, sources, links,
    radii: count(all.map(el => getComputedStyle(el).borderRadius.replace(/[\d.]+e\+\d+px/g, '999px'))),
    shadows: count(all.map(el => getComputedStyle(el).boxShadow)),
    root_css_variables: Object.fromEntries(Object.entries(rootVariables).slice(0, 80)),
  };
}
"""


def sample_screen(page: Page) -> Counter:
    return Counter(page.evaluate(SAMPLE_SCREEN_JS))


def measure_design(page: Page, screens: list[Counter]) -> dict:
    raw = page.evaluate(MEASURE_DESIGN_JS)
    visible_points = sum(screens, Counter())
    return {
        "colors": {
            "surfaces": _surfaces(visible_points),
            "text": _text_colors(raw["texts"]),
            "vivid": _vivid_colors(visible_points, raw["texts"], raw["buttons"]),
        },
        "buttons": _group(raw["buttons"], weight=lambda b: b["area"], limit=MAX_BUTTON_STYLES),
        "fonts": _fonts(raw),
        "text_styles": _text_styles(raw["texts"]),
        "radii": raw["radii"],
        "shadows": raw["shadows"],
        "root_css_variables": raw["root_css_variables"],
    }


def _surfaces(points: Counter) -> list[dict]:
    total = sum(points.values()) or 1
    return [
        {"color": color, "share_of_page": f"{100 * count / total:.1f}%"}
        for color, count in points.most_common(MAX_SURFACES)
    ]


def _ink(text: dict) -> float:
    """How much of the page a piece of text covers."""
    return text["chars"] * text["style"]["size_px"] ** 2


def _text_colors(texts: list[dict]) -> list[dict]:
    ink = Counter()
    for text in texts:
        ink[text["color"]] += _ink(text)
    total = sum(ink.values()) or 1
    return [{"color": c, "share_of_text": f"{100 * v / total:.1f}%"} for c, v in ink.most_common(8)]


def _vivid_colors(points: Counter, texts: list[dict], buttons: list[dict]) -> list[dict]:
    """The colours that carry the brand, strongest first, and what each is used for."""
    uses = defaultdict(set)
    area = Counter()
    for color, count in points.items():
        if _is_vivid(color):
            uses[color].add("surface")
            area[color] += count * 169  # one grid point stands for 13x13 px
    for button in buttons:
        if _is_vivid(button["style"]["background"]):
            uses[button["style"]["background"]].add("button")
            area[button["style"]["background"]] += button["area"]
    for text in texts:
        if _is_vivid(text["color"]):
            uses[text["color"]].add("text")
            area[text["color"]] += _ink(text) * 0.2  # letters fill roughly a fifth of their box
    total = sum(area.values()) or 1
    return [
        {"color": c, "share_of_vivid": f"{100 * v / total:.0f}%", "used_for": sorted(uses[c])}
        for c, v in area.most_common(8)
    ]


def _is_vivid(color: str) -> bool:
    if not color.startswith("rgb"):
        return False
    r, g, b = [float(n) for n in color[color.index("(") + 1:-1].split(",")[:3]]
    return max(r, g, b) - min(r, g, b) >= VIVID_SPREAD


def _text_styles(texts: list[dict]) -> list[dict]:
    styles = _group(texts, weight=_ink, limit=MAX_TEXT_STYLES, tags=True)
    return sorted(styles, key=lambda s: -s["size_px"])


def _group(items: list[dict], weight, limit: int, tags: bool = False) -> list[dict]:
    groups = defaultdict(list)
    for item in items:
        groups[tuple(item["style"].items())].append(item)
    ranked = sorted(groups.items(), key=lambda g: -sum(weight(i) for i in g[1]))[:limit]
    total = sum(weight(i) for i in items) or 1
    described = []
    for style, members in ranked:
        entry = {**dict(style), "uses": len(members), "share": f"{100 * sum(weight(m) for m in members) / total:.1f}%",
                 "sections": sorted({m["section"] for m in members})}
        if tags:
            entry["tags"] = [tag for tag, _ in Counter(m["tag"] for m in members).most_common(3)]
            entry["colors"] = [color for color, _ in Counter(m["color"] for m in members).most_common(2)]
        described.append(entry)
    return described


def _fonts(raw: dict) -> list[dict]:
    ink = Counter()
    weights = defaultdict(set)
    for text in raw["texts"]:
        ink[text["style"]["family"]] += _ink(text)
        weights[text["style"]["family"]].add(text["style"]["weight"])
    total = sum(ink.values()) or 1
    linked = " ".join(raw["links"])
    return [
        {"family": name, "share_of_text": f"{100 * v / total:.0f}%", "weights": sorted(weights[name]),
         "loaded_from": _font_source(name, raw["sources"].get(name, ""), linked)}
        for name, v in ink.most_common(5)
    ]


def _font_source(name: str, source: str, linked: str) -> str:
    in_link = name.lower().replace(" ", "") in linked.lower().replace("+", "").replace("-", "").replace("%20", "")
    if "gstatic" in source or "googleapis" in source or (in_link and "googleapis" in linked):
        return "Google Fonts"
    if "fontshare" in source or (in_link and "fontshare" in linked):
        return "Fontshare"
    if "typekit" in source or "typekit" in linked:
        return "Adobe Fonts (paid)"
    return "the site's own files" if source else "unknown"
