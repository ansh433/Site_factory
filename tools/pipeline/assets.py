"""List every image and video on the phone page, with a crop of each for Codex to look at.

The crops stay in .work/ (git-ignored). They show Codex the subject, framing and light it
has to match with a NEW image; they are never used as artwork.
"""

import json
from collections import defaultdict
from pathlib import Path

from playwright.sync_api import Browser, Page

MAX_ASSETS = 90
SET_MIN, SET_EXAMPLES = 7, 4  # a wall of 27 same-size clips is one set; a few examples show it
SMALL_PX = 220  # small pictures are cropped at full device resolution, or they come out as a blur
ASSETS_PER_SHEET = 20

FIND_ASSETS_JS = r"""
(limit) => {
  const visible = (el) => {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    return b.width >= 24 && b.height >= 24 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const backgroundUrl = (el) => (getComputedStyle(el).backgroundImage.match(/url\(["']?([^"')]+)/) || [])[1];
  const candidates = [...document.querySelectorAll('body *')].filter(el => {
    if (el.parentElement?.closest('svg')) return false;
    const tag = el.tagName.toLowerCase();
    if (!['img', 'video', 'canvas', 'iframe', 'svg'].includes(tag) && !backgroundUrl(el)) return false;
    if (!visible(el)) return false;
    const b = el.getBoundingClientRect();
    return tag !== 'svg' || (b.width >= 56 && b.height >= 40);  // smaller ones are icons
  });
  const sourceOf = (el) => {
    const tag = el.tagName.toLowerCase();
    return tag === 'img' ? el.currentSrc : tag === 'video' ? (el.poster || el.currentSrc || el.querySelector('source')?.src) : backgroundUrl(el);
  };
  const areaOf = (el) => { const b = el.getBoundingClientRect(); return b.width * b.height; };
  // One entry per picture, taken from the place where it is shown largest.
  const uses = new Map();
  for (const el of candidates) {
    const key = sourceOf(el) || el;
    uses.set(key, [...(uses.get(key) || []), el]);
  }
  const entries = [];
  for (const group of uses.values()) {
    if (entries.length >= limit) break;
    const el = group.reduce((largest, other) => areaOf(other) > areaOf(largest) ? other : largest);
    const tag = el.tagName.toLowerCase(), b = el.getBoundingClientRect(), s = getComputedStyle(el);
    const source = sourceOf(el);
    const boxOf = (one) => {
      const r = one.getBoundingClientRect();
      return { x: Math.round(r.left), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height) };
    };
    const entry = {
      ref: 'R' + String(entries.length + 1).padStart(2, '0'),
      kind: ['img', 'video', 'canvas', 'iframe', 'svg'].includes(tag) ? { img: 'image', svg: 'drawing', iframe: 'embed' }[tag] || tag : 'background image',
      section: Number(el.closest('[data-factory-section]')?.dataset.factorySection || 0),
      ...boxOf(el), aspect: +(b.width / b.height).toFixed(3), fit: s.objectFit, position: s.objectPosition,
      radius: s.borderRadius, file_type: ((source || '').split(/[?#]/)[0].match(/\.(\w{3,4})$/) || [])[1] || null,
      natural_size: tag === 'img' ? `${el.naturalWidth}x${el.naturalHeight}` : tag === 'video' ? `${el.videoWidth}x${el.videoHeight}` : null,
      in_header_or_footer: !!el.closest('header, footer'), also_at: group.filter(one => one !== el).map(boxOf),
    };
    el.dataset.factoryAsset = entry.ref;
    entries.push(entry);
  }
  const icons = {};
  for (const el of document.querySelectorAll('svg, img')) {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!visible(el) && b.width < 10 || b.width > 55 || b.width < 10) continue;
    const drawn = el.querySelector?.('path, line, circle, rect, polyline');
    const d = drawn ? getComputedStyle(drawn) : null;
    const key = `${Math.round(b.width)}px ${el.tagName.toLowerCase()} ` + (d ? (d.stroke !== 'none' ? `outline ${d.strokeWidth}` : 'filled') : 'picture');
    icons[key] = (icons[key] || 0) + 1;
  }
  return { assets: entries, icon_styles: Object.entries(icons).sort((a, b) => b[1] - a[1]).slice(0, 10).map(([style, uses]) => ({ style, uses })) };
}
"""


# Hides text, headers and badges lying over an image, so the crop shows only the image.
ISOLATE_CSS = """
html[data-factory-crop] * { visibility: hidden !important; opacity: 1 !important; }
html[data-factory-crop] [data-factory-cropping], html[data-factory-crop] svg[data-factory-cropping] * { visibility: visible !important; }
"""


# Endless marquees never hold still for a photo; cancelling puts them back at their start.
STOP_LOOPS_JS = """
() => document.getAnimations()
  .filter(animation => animation.effect?.getComputedTiming().endTime === Infinity)
  .forEach(animation => animation.cancel())
"""


def list_assets(page: Page, crops_dir: Path) -> dict:
    """Find the assets and save a crop of each into `crops_dir`."""
    crops_dir.mkdir(exist_ok=True)
    for old_crop in crops_dir.glob("*.png"):
        old_crop.unlink()
    found = page.evaluate(FIND_ASSETS_JS, MAX_ASSETS)
    found["assets"] = _shorten_sets(found["assets"])
    page.evaluate(STOP_LOOPS_JS)
    page.add_style_tag(content=ISOLATE_CSS)
    page.evaluate("document.documentElement.dataset.factoryCrop = ''")
    for asset in found["assets"]:
        element = page.locator(f'[data-factory-asset="{asset["ref"]}"]').first
        try:
            element.evaluate("el => { el.dataset.factoryCropping = '' }")
            element.screenshot(path=str(crops_dir / f"{asset['ref']}.png"), scale="device" if asset["w"] < SMALL_PX else "css", timeout=2500)
        except Exception:
            asset["crop"] = "missing: hidden or always moving"
        element.evaluate("el => { delete el.dataset.factoryCropping }")
        if not asset["also_at"]:
            asset.pop("also_at")
    page.evaluate("delete document.documentElement.dataset.factoryCrop")
    return found


def _shorten_sets(assets: list[dict]) -> list[dict]:
    """Keep a few examples of large same-size groups (marquees, galleries) and note how many there are."""
    sets = defaultdict(list)
    for asset in assets:
        sets[(asset["section"], asset["kind"], asset["w"], asset["h"])].append(asset)
    kept = []
    for asset in assets:
        group = sets[(asset["section"], asset["kind"], asset["w"], asset["h"])]
        if len(group) < SET_MIN:
            kept.append(asset)
        elif group.index(asset) < SET_EXAMPLES:
            kept.append({**asset, "example_from_set_of": len(group)})
    return kept


def draw_asset_sheets(browser: Browser, assets: list[dict], crops_dir: Path, output_dir: Path) -> list[Path]:
    """Put the crops on labelled sheets, so Codex sees all of them in a few images."""
    with_crops = [a for a in assets if (crops_dir / f"{a['ref']}.png").exists()]
    page = browser.new_page(viewport={"width": 1200, "height": 900})
    sheet_paths = []
    for start in range(0, len(with_crops), ASSETS_PER_SHEET):
        cells = "".join(
            f'<figure><img src="{(crops_dir / (a["ref"] + ".png")).resolve().as_uri()}">'
            f"<figcaption><b>{a['ref']}</b> {a['kind']}, section {a['section']}, {a['w']}x{a['h']}</figcaption></figure>"
            for a in with_crops[start:start + ASSETS_PER_SHEET]
        )
        html_path = crops_dir / "sheet.html"
        html_path.write_text(
            "<!doctype html><meta charset=utf-8><style>body{margin:16px;display:grid;grid-template-columns:repeat(5,1fr);gap:16px;"
            "background:#8a8a8a;font:13px sans-serif}figure{margin:0}img{width:100%;height:230px;object-fit:contain}"
            f"figcaption{{background:#fff;padding:3px 6px}}</style>{cells}"
        )
        page.goto(html_path.resolve().as_uri())
        path = output_dir / f"assets-sheet-{len(sheet_paths) + 1}.png"
        page.screenshot(path=str(path), full_page=True)
        sheet_paths.append(path)
        html_path.unlink()
    page.close()
    return sheet_paths


def save_assets(found: dict, path: Path) -> Path:
    path.write_text(json.dumps(found, indent=1, ensure_ascii=False))
    return path
