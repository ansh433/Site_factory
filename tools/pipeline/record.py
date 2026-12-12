"""Record a website at phone and desktop sizes with Playwright.

Each viewport gets a slow-scroll video (.webm) plus a full-page screenshot,
so nobody has to screen-record anything by hand.
"""

from pathlib import Path

from playwright.sync_api import Browser, Page, sync_playwright

DESKTOP_VIEWPORT = {"width": 1440, "height": 900}
PHONE_DEVICE = "iPhone 14"

SCROLL_STEP_PX = 250
SCROLL_PAUSE_MS = 700
MAX_SCROLL_STEPS = 80  # caps a single recording at roughly one minute
PAGE_LOAD_TIMEOUT_MS = 45_000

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
    _hover_navigation(page)
    _slow_scroll_to_bottom(page)

    screenshot_path = output_dir / f"{label}-fullpage.png"
    page.screenshot(path=str(screenshot_path), full_page=True)

    temporary_video_path = Path(page.video.path())
    context.close()  # the video file is only finalised once the context closes

    video_path = output_dir / f"{label}.webm"
    temporary_video_path.rename(video_path)
    return {f"{label}_video": video_path, f"{label}_screenshot": screenshot_path}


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
