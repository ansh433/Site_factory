"""Record a website with Playwright, phone first.

Phone: loads like a phone, swipes to the bottom, opens the menu and accordions, swipes
carousels, and measures layout, colours, typography, assets and movement along the way.
Desktop: slow scroll, screenshots, colours and typography.
"""

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from assets import draw_asset_sheets, list_assets, save_assets
from design import measure_design, sample_screen
from gestures import Thumb, swipe_to_bottom, try_controls
from layout import mark_sections, measure_layout
from motion import MOTION_PROBE_JS, read_motion, set_phase
from popups import accept_cookies, close_popups
from system import describe_system

DESKTOP_VIEWPORT = {"width": 1440, "height": 900}
PHONE_DEVICE = "iPhone 14"
PHONE_VIEWPORT = {"width": 390, "height": 844}  # full screen; Playwright's preset subtracts Safari's bars

DESKTOP_SCROLL_STEP_PX = 250
DESKTOP_SCROLL_PAUSE_MS = 700
MAX_DESKTOP_SCROLL_STEPS = 160
MAX_PHONE_SCREENS = 32  # screenshots sent to Codex
MAX_DESKTOP_SCREENS = 18

IGNORED_PHASE = "ignore"  # movement caused by our own jumping around for screenshots

PAGE_LOAD_TIMEOUT_MS = 45_000
LATE_POPUP_MS = 2_500  # offers and newsletter popups often open a moment after the page
QUIET_TIMEOUT_MS = 8_000  # chat widgets and analytics never go quiet; do not wait for them forever


class BlockedPageError(Exception):
    """Something covers the page, so the recording would be useless. Raised before Codex is used."""


@dataclass
class Recording:
    images: list[Path]  # phone screens, opened states, asset sheets, then desktop screens
    phone_layout: Path
    phone_design: Path
    desktop_design: Path
    phone_assets: Path
    phone_system: Path
    motion: Path


def record_site(url: str, output_dir: Path) -> Recording:
    """Record `url` on phone and desktop into `output_dir`."""
    _empty(output_dir)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            phone = _record_phone(browser, _phone_device(playwright), url, output_dir)
            desktop = _record_desktop(browser, url, output_dir)
        finally:
            browser.close()
    return Recording(
        images=phone["images"] + desktop["images"],
        phone_layout=phone["layout"],
        phone_design=phone["design"],
        desktop_design=desktop["design"],
        phone_assets=phone["assets"],
        phone_system=phone["system"],
        motion=phone["motion"],
    )


def record_phone(url: str, output_dir: Path) -> None:
    """Phone only: how compare.py measures a page we built."""
    _empty(output_dir)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            _record_phone(browser, _phone_device(playwright), url, output_dir)
        finally:
            browser.close()


def _phone_device(playwright: Playwright) -> dict:
    device = {**playwright.devices[PHONE_DEVICE], "viewport": PHONE_VIEWPORT}
    device.pop("default_browser_type", None)
    return device


def _empty(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for old_file in [*output_dir.glob("*.png"), *output_dir.glob("*.webm")]:
        old_file.unlink()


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
    layout = measure_layout(page)
    layout_path = _save_json(output_dir / "layout-phone.json", layout)
    images, screen_colors = _screenshot_screens(page, output_dir, "phone", MAX_PHONE_SCREENS)
    design = measure_design(page, screen_colors)
    design_path = _save_json(output_dir / "design-phone.json", design)
    system_path = _save_json(output_dir / "system-phone.json", describe_system(layout, design))
    crops_dir = output_dir / "assets"
    found_assets = list_assets(page, crops_dir)
    assets_path = save_assets(found_assets, output_dir / "assets-phone.json")
    sheets = draw_asset_sheets(browser, found_assets["assets"], crops_dir, output_dir)

    controls, state_images = try_controls(page, thumb, output_dir)
    _check_page_was_usable(controls, output_dir)
    movements = read_motion(page)
    movements.pop(IGNORED_PHASE, None)
    motion_path = _save_json(output_dir / "motion.json", {
        "screen": PHONE_VIEWPORT, "controls": controls, "movements": movements,
    })
    _finish_video(context, page, output_dir / "phone.webm")
    return {"images": images + state_images + sheets, "layout": layout_path, "design": design_path,
            "assets": assets_path, "system": system_path, "motion": motion_path}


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
    _hover_navigation(page)
    _slow_scroll_to_bottom(page)
    mark_sections(page)
    images, screen_colors = _screenshot_screens(page, output_dir, "desktop", MAX_DESKTOP_SCREENS)
    design_path = _save_json(output_dir / "design-desktop.json", measure_design(page, screen_colors))
    _finish_video(context, page, output_dir / "desktop.webm")
    return {"images": images, "design": design_path}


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


def _save_json(path: Path, data: dict) -> Path:
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    return path


def _screenshot_screens(page: Page, output_dir: Path, label: str, limit: int) -> tuple[list[Path], list[Counter]]:
    """One screenshot per screen height (a single full-page image gets shrunk until it is unreadable),
    plus the colours visible on each screen."""
    screen_height = page.viewport_size["height"]
    page_height = page.evaluate("document.documentElement.scrollHeight")
    paths, screen_colors = [], []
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
        screen_colors.append(sample_screen(page))
    if limit * screen_height < page_height:
        print(f"   {label}: page is longer than {limit} screens; the rest is not in the screenshots")
    return paths, screen_colors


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
