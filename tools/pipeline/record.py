"""Record a website with Playwright, phone first.

Phone: loads like a phone, swipes to the bottom, opens the menu and accordions, swipes
carousels, and measures the layout, styles and every movement along the way.
Desktop: slow scroll, screenshots and styles.
"""

import json
from dataclasses import dataclass
from pathlib import Path

from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from gestures import Thumb, swipe_to_bottom, try_controls
from layout import measure_layout
from motion import MOTION_PROBE_JS, read_motion, set_phase
from popups import accept_cookies, close_popups

DESKTOP_VIEWPORT = {"width": 1440, "height": 900}
PHONE_DEVICE = "iPhone 14"
PHONE_VIEWPORT = {"width": 390, "height": 844}  # full screen; Playwright's preset subtracts Safari's bars

DESKTOP_SCROLL_STEP_PX = 250
DESKTOP_SCROLL_PAUSE_MS = 700
MAX_DESKTOP_SCROLL_STEPS = 160
MAX_PHONE_SCREENS = 24  # screenshots sent to Codex
MAX_DESKTOP_SCREENS = 12

IGNORED_PHASE = "ignore"  # movement caused by our own jumping around for screenshots

PAGE_LOAD_TIMEOUT_MS = 45_000
LATE_POPUP_MS = 2_500  # offers and newsletter popups often open a moment after the page
QUIET_TIMEOUT_MS = 8_000  # chat widgets and analytics never go quiet; do not wait for them forever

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


class BlockedPageError(Exception):
    """Something covers the page, so the recording would be useless. Raised before Codex is used."""


@dataclass
class Recording:
    images: list[Path]  # phone screens, opened states, then desktop screens
    phone_layout: Path
    phone_styles: Path
    desktop_styles: Path
    motion: Path


def record_site(url: str, output_dir: Path) -> Recording:
    """Record `url` on phone and desktop into `output_dir`."""
    output_dir.mkdir(parents=True, exist_ok=True)
    for old_file in [*output_dir.glob("*.png"), *output_dir.glob("*.webm")]:
        old_file.unlink()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        phone_device = {**playwright.devices[PHONE_DEVICE], "viewport": PHONE_VIEWPORT}
        phone_device.pop("default_browser_type", None)
        try:
            phone = _record_phone(browser, phone_device, url, output_dir)
            desktop = _record_desktop(browser, url, output_dir)
        finally:
            browser.close()
    return Recording(
        images=phone["images"] + desktop["images"],
        phone_layout=phone["layout"],
        phone_styles=phone["styles"],
        desktop_styles=desktop["styles"],
        motion=phone["motion"],
    )


def _record_phone(browser: Browser, device: dict, url: str, output_dir: Path) -> dict:
    context = browser.new_context(**device, record_video_dir=str(output_dir), record_video_size=PHONE_VIEWPORT)
    context.add_init_script(MOTION_PROBE_JS)
    page = context.new_page()
    _open_page(page, url)
    set_phase(page, "scroll")

    thumb = Thumb(page)
    swipe_to_bottom(page, thumb)
    set_phase(page, IGNORED_PHASE)
    page.evaluate("scrollTo({ top: 0, behavior: 'instant' })")  # sticky headers must be measured at the top
    page.wait_for_timeout(600)
    close_popups(page)
    styles_path = _save_json(output_dir / "styles-phone.json", _measure_styles(page))
    layout_path = _save_json(output_dir / "layout-phone.json", measure_layout(page))
    images = _screenshot_screens(page, output_dir, "phone", MAX_PHONE_SCREENS)

    controls, state_images = try_controls(page, thumb, output_dir)
    _check_page_was_usable(controls, output_dir)
    movements = read_motion(page)
    movements.pop(IGNORED_PHASE, None)
    motion_path = _save_json(output_dir / "motion.json", {
        "screen": PHONE_VIEWPORT, "controls": controls, "movements": movements,
    })
    _finish_video(context, page, output_dir / "phone.webm")
    return {"images": images + state_images, "layout": layout_path, "styles": styles_path, "motion": motion_path}


def _check_page_was_usable(controls: dict, output_dir: Path) -> None:
    presses = [p for p in [controls["menu"], *controls["accordions"], *controls["tabs"]] if p]
    if presses and not any(p["pressed"] for p in presses):
        raise BlockedPageError(f"every tap failed, so something covers the page. Look at {output_dir}/phone-01.png")


def _record_desktop(browser: Browser, url: str, output_dir: Path) -> dict:
    context = browser.new_context(
        viewport=DESKTOP_VIEWPORT, record_video_dir=str(output_dir), record_video_size=DESKTOP_VIEWPORT,
    )
    page = context.new_page()
    _open_page(page, url)
    styles_path = _save_json(output_dir / "styles-desktop.json", _measure_styles(page))
    _hover_navigation(page)
    _slow_scroll_to_bottom(page)
    images = _screenshot_screens(page, output_dir, "desktop", MAX_DESKTOP_SCREENS)
    _finish_video(context, page, output_dir / "desktop.webm")
    return {"images": images, "styles": styles_path}


def _open_page(page: Page, url: str) -> None:
    page.goto(url, wait_until="domcontentloaded", timeout=PAGE_LOAD_TIMEOUT_MS)
    for state in ("load", "networkidle"):
        try:
            page.wait_for_load_state(state, timeout=QUIET_TIMEOUT_MS)
        except PlaywrightTimeoutError:
            pass  # the page is usable; something in the background is still loading
    accept_cookies(page)
    page.wait_for_timeout(LATE_POPUP_MS)
    close_popups(page)


def _measure_styles(page: Page) -> dict:
    return page.evaluate(MEASURE_STYLES_JS, TOP_VALUES_PER_PROPERTY)


def _save_json(path: Path, data: dict) -> Path:
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    return path


def _screenshot_screens(page: Page, output_dir: Path, label: str, limit: int) -> list[Path]:
    """One screenshot per screen height. A single full-page image gets shrunk until it is unreadable."""
    screen_height = page.viewport_size["height"]
    page_height = page.evaluate("document.documentElement.scrollHeight")
    paths = []
    for index in range(limit):
        top = index * screen_height
        if top >= page_height:
            break
        page.evaluate("top => scrollTo({ top, behavior: 'instant' })", top)
        page.wait_for_timeout(350)
        close_popups(page)
        path = output_dir / f"{label}-{index + 1:02d}.png"
        page.screenshot(path=str(path), scale="css")
        paths.append(path)
    if limit * screen_height < page_height:
        print(f"   {label}: page is longer than {limit} screens; the rest is not in the screenshots")
    return paths


def _finish_video(context: BrowserContext, page: Page, video_path: Path) -> None:
    temporary_path = Path(page.video.path())
    context.close()  # the video file is only finalised once the context closes
    temporary_path.replace(video_path)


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
    for _ in range(MAX_DESKTOP_SCROLL_STEPS):
        page.mouse.wheel(0, DESKTOP_SCROLL_STEP_PX)
        page.wait_for_timeout(DESKTOP_SCROLL_PAUSE_MS)
        reached_bottom = page.evaluate(
            "window.innerHeight + window.scrollY >= document.body.scrollHeight - 2"
        )
        if reached_bottom:
            page.wait_for_timeout(1500)
            return
