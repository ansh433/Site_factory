"""Record a website at phone and desktop sizes with Playwright.

Each viewport gets a slow-scroll video (.webm) plus a full-page screenshot,
so nobody has to screen-record anything by hand. The desktop pass also
reads the page's real CSS values (colors, fonts, sizes, radius, shadows)
into styles.json, so Gemini copies tokens instead of guessing from pixels.
"""

import json
from pathlib import Path

from playwright.sync_api import Browser, Page, sync_playwright

DESKTOP_VIEWPORT = {"width": 1440, "height": 900}
PHONE_DEVICE = "iPhone 14"

SCROLL_STEP_PX = 250
SCROLL_PAUSE_MS = 700
MAX_SCROLL_STEPS = 80  # caps a single recording at roughly one minute
PAGE_LOAD_TIMEOUT_MS = 45_000

TOP_VALUES_PER_PROPERTY = 12

MEASURE_STYLES_JS = """
(limit) => {
  const counts = {};
  const bump = (key, value) => {
    if (!value || value === 'none' || value === 'normal' || value === '0px'
        || value === 'rgba(0, 0, 0, 0)' || value === 'transparent') return;
    counts[key] ??= {};
    counts[key][value] = (counts[key][value] || 0) + 1;
  };
  const visible = [...document.querySelectorAll('body *')].filter(el => {
    const box = el.getBoundingClientRect();
    return box.width > 0 && box.height > 0;
  });
  for (const el of visible) {
    const s = getComputedStyle(el);
    const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (hasText) { bump('text color', s.color); bump('font family', s.fontFamily); }
    bump('background color', s.backgroundColor);
    if (parseFloat(s.borderTopWidth) > 0) bump('border', s.borderTopWidth + ' ' + s.borderTopStyle + ' ' + s.borderTopColor);
    bump('border radius', s.borderRadius);
    bump('box shadow', s.boxShadow);
    if (s.backgroundImage.includes('gradient')) bump('gradient', s.backgroundImage.slice(0, 200));
  }
  const top = obj => Object.entries(obj || {}).sort((a, b) => b[1] - a[1]).slice(0, limit)
    .map(([value, uses]) => ({ value, uses }));
  const typeScale = {};
  for (const tag of ['h1', 'h2', 'h3', 'h4', 'p', 'a', 'button', 'small', 'li']) {
    const el = document.querySelector(tag);
    if (!el) continue;
    const s = getComputedStyle(el);
    typeScale[tag] = { size: s.fontSize, weight: s.fontWeight, lineHeight: s.lineHeight,
                       letterSpacing: s.letterSpacing, transform: s.textTransform, family: s.fontFamily };
  }
  const rootVariables = {};
  for (const sheet of document.styleSheets) {
    let rules; try { rules = sheet.cssRules; } catch { continue; }
    for (const rule of rules) {
      if (rule.selectorText !== ':root' || !rule.style) continue;
      for (const name of rule.style) if (name.startsWith('--')) rootVariables[name] = rule.style.getPropertyValue(name).trim();
    }
  }
  const containerWidths = visible.map(el => getComputedStyle(el).maxWidth)
    .filter(w => w.endsWith('px') && parseFloat(w) >= 600);
  const widthCounts = {}; containerWidths.forEach(w => widthCounts[w] = (widthCounts[w] || 0) + 1);
  return {
    most_used: Object.fromEntries(Object.entries(counts).map(([k, v]) => [k, top(v)])),
    type_scale: typeScale,
    container_max_widths: top(widthCounts),
    root_css_variables: Object.fromEntries(Object.entries(rootVariables).slice(0, 80)),
  };
}
"""

COOKIE_BUTTON_LABELS = ["Accept all", "Accept", "I agree", "Agree", "Got it", "Allow all"]


def record_site(url: str, output_dir: Path) -> dict[str, Path]:
    """Record `url` at both viewports. Returns paths to the videos and screenshots."""
    output_dir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        phone_device = playwright.devices[PHONE_DEVICE]
        try:
            desktop = _record_viewport(
                browser, url, output_dir, "desktop",
                {"viewport": DESKTOP_VIEWPORT},
                video_size=DESKTOP_VIEWPORT,
            )
            phone = _record_viewport(
                browser, url, output_dir, "phone",
                dict(phone_device),
                video_size=phone_device["viewport"],
            )
        finally:
            browser.close()
    return {**desktop, **phone}


def _measure_styles(page: Page, output_dir: Path) -> Path:
    styles = page.evaluate(MEASURE_STYLES_JS, TOP_VALUES_PER_PROPERTY)
    styles_path = output_dir / "styles.json"
    styles_path.write_text(json.dumps(styles, indent=2))
    return styles_path


def _record_viewport(
    browser: Browser,
    url: str,
    output_dir: Path,
    label: str,
    context_options: dict,
    video_size: dict,
) -> dict[str, Path]:
    context = browser.new_context(
        **context_options,
        record_video_dir=str(output_dir),
        record_video_size=video_size,
    )
    page = context.new_page()
    page.goto(url, wait_until="networkidle", timeout=PAGE_LOAD_TIMEOUT_MS)
    _dismiss_cookie_banner(page)
    page.wait_for_timeout(1500)
    measured = {}
    if label == "desktop":
        measured["styles"] = _measure_styles(page, output_dir)
    _hover_navigation(page)
    _slow_scroll_to_bottom(page)

    screenshot_path = output_dir / f"{label}-fullpage.png"
    page.screenshot(path=str(screenshot_path), full_page=True)

    temporary_video_path = Path(page.video.path())
    context.close()  # the video file is only finalised once the context closes

    video_path = output_dir / f"{label}.webm"
    temporary_video_path.rename(video_path)
    return {f"{label}_video": video_path, f"{label}_screenshot": screenshot_path, **measured}


def _dismiss_cookie_banner(page: Page) -> None:
    for label in COOKIE_BUTTON_LABELS:
        button = page.get_by_role("button", name=label, exact=False).first
        try:
            if button.is_visible(timeout=500):
                button.click(timeout=1000)
                return
        except Exception:
            continue


def _hover_navigation(page: Page) -> None:
    """Hover the first few nav links so dropdowns and hover states show in the video."""
    nav_links = page.locator("nav a, header a").all()[:6]
    for link in nav_links:
        try:
            link.hover(timeout=800)
            page.wait_for_timeout(400)
        except Exception:
            continue


def _slow_scroll_to_bottom(page: Page) -> None:
    for _ in range(MAX_SCROLL_STEPS):
        page.mouse.wheel(0, SCROLL_STEP_PX)
        page.wait_for_timeout(SCROLL_PAUSE_MS)
        reached_bottom = page.evaluate(
            "window.innerHeight + window.scrollY >= document.body.scrollHeight - 2"
        )
        if reached_bottom:
            page.wait_for_timeout(1500)
            return
