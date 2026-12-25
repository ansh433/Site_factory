"""Use a page the way a thumb does: swipe-scroll, open the menu, open accordions, swipe carousels.

Only presses controls that change the page in place. Links, form fields and submit buttons
are never pressed.
"""

from pathlib import Path

from playwright.sync_api import CDPSession, Page

from motion import set_phase
from popups import close_popups

MAX_SETTLE_MS = 3000
SETTLE_MS = 1200  # long enough for a menu or slide to finish moving
SWIPE_STEPS = 24
STEP_MS = 16
HOLD_MS = 220  # scroll effects freeze while the finger rests; timed animations keep going
PAUSE_BETWEEN_SWIPES_MS = 550
SCROLL_SWIPE_PX = 420
MAX_SCROLL_SWIPES = 120  # stops endless feeds
MAX_ACCORDIONS = 3
MAX_TABS = 3
MAX_CAROUSELS = 4

# Tags the controls worth pressing with data-factory-target, so Python can find them again.
FIND_CONTROLS_JS = r"""
() => {
  const visible = (el) => {
    const box = el.getBoundingClientRect(), style = getComputedStyle(el);
    return box.width > 0 && box.height > 0 && style.visibility !== 'hidden' && style.pointerEvents !== 'none';
  };
  const isPlainButton = (el) => {
    const link = el.closest('a[href]');
    if (link && !link.getAttribute('href').startsWith('#')) return false;
    return !el.closest('form') && el.getAttribute('type') !== 'submit';
  };
  const mark = (el, name) => { el.dataset.factoryTarget = name; return name; };
  const nameOf = (el) => [el.getAttribute('aria-label'), el.id, el.getAttribute('class'), el.textContent.trim().slice(0, 20)].join(' ');

  const topButtons = [...document.querySelectorAll('button, [role=button], label[for], summary, a[href^="#"], [aria-expanded]')]
    .filter(el => visible(el) && isPlainButton(el) && el.getBoundingClientRect().top + scrollY < 160);
  const menu = topButtons.find(el => /menu|burger|hamburger|nav-?toggle|navbar-toggle/i.test(nameOf(el)))
    || topButtons.find(el => el.closest('header, nav') && el.hasAttribute('aria-expanded'));
  if (menu) mark(menu, 'menu');

  const accordions = [...document.querySelectorAll('details:not([open]) > summary, [aria-expanded="false"]')]
    .filter(el => el !== menu && visible(el) && isPlainButton(el) && !el.closest('header, nav') && !el.hasAttribute('aria-haspopup'));
  const tabs = [...document.querySelectorAll('[role=tab][aria-selected="false"]')].filter(el => visible(el) && isPlainButton(el));

  const scrollers = [...document.querySelectorAll('body *')].filter(el =>
    /auto|scroll/.test(getComputedStyle(el).overflowX) && el.scrollWidth > el.clientWidth + 40 && visible(el) && el.clientHeight > 80);
  const libraries = [...document.querySelectorAll(
    '.swiper, .embla, .slick-slider, .splide, .keen-slider, .flickity-enabled, .glide, [aria-roledescription=carousel]')].filter(visible);
  const carousels = [...new Set([...scrollers, ...libraries])].filter((el, _, all) => !all.some(o => o !== el && o.contains(el)));

  return {
    menu: menu ? 'menu' : null,
    accordions: accordions.map((el, i) => mark(el, `accordion-${i + 1}`)),
    tabs: tabs.map((el, i) => mark(el, `tab-${i + 1}`)),
    carousels: carousels.map((el, i) => mark(el, `carousel-${i + 1}`)),
  };
}
"""

DESCRIBE_CAROUSEL_JS = r"""
(root) => {
  const all = [root, ...root.querySelectorAll('*')];
  const scroller = all.find(el => /auto|scroll/.test(getComputedStyle(el).overflowX) && el.scrollWidth > el.clientWidth + 40);
  const track = scroller || all.filter(el => el.children.length > 1).sort((a, b) => b.scrollWidth - a.scrollWidth)[0] || root;
  let slides = [...track.children].filter(el => el.getBoundingClientRect().width > 40);
  if (slides.length === 1 && slides[0].children.length > 1) slides = [...slides[0].children];
  const boxes = slides.map(el => el.getBoundingClientRect());
  const width = boxes[0]?.width || 0;
  return {
    type: scroller ? 'native scroll' : 'script-driven',
    scroll_snap: scroller ? getComputedStyle(scroller).scrollSnapType : null,
    snap_align: slides[0] ? getComputedStyle(slides[0]).scrollSnapAlign : null,
    slides: slides.length, slide_width_px: Math.round(width),
    gap_px: boxes.length > 1 ? Math.round(boxes[1].left - boxes[0].right) : 0,
    slides_visible: width ? +(root.clientWidth / width).toFixed(2) : null,
    first_slide_left_px: Math.round(boxes[0]?.left ?? 0),
  };
}
"""


class Thumb:
    """Sends real touch events, so touch handlers and scroll snapping behave as on a phone."""

    def __init__(self, page: Page):
        self._page = page
        self._devtools: CDPSession = page.context.new_cdp_session(page)

    def swipe(self, start: tuple[float, float], end: tuple[float, float], hold_halfway: bool = False) -> None:
        self._touch("touchStart", start)
        for step in range(1, SWIPE_STEPS + 1):
            share = step / SWIPE_STEPS
            self._touch("touchMove", (start[0] + (end[0] - start[0]) * share, start[1] + (end[1] - start[1]) * share))
            self._page.wait_for_timeout(STEP_MS)
            if hold_halfway and step == SWIPE_STEPS // 2:
                self._page.wait_for_timeout(HOLD_MS)
        self._touch("touchEnd", None)

    def _touch(self, event: str, point: tuple[float, float] | None) -> None:
        touch_points = [{"x": point[0], "y": point[1]}] if point else []
        self._devtools.send("Input.dispatchTouchEvent", {"type": event, "touchPoints": touch_points})


def swipe_to_bottom(page: Page, thumb: Thumb) -> None:
    size = page.viewport_size
    # Near the right edge, so the swipe does not grab a carousel in the middle of the page.
    x, start_y = size["width"] - 12, size["height"] * 0.78
    unmoved_swipes = 0
    for _ in range(MAX_SCROLL_SWIPES):
        close_popups(page)
        before = page.evaluate("scrollY")
        thumb.swipe((x, start_y), (x, start_y - SCROLL_SWIPE_PX), hold_halfway=True)
        page.wait_for_timeout(PAUSE_BETWEEN_SWIPES_MS)
        after = page.evaluate("scrollY")
        at_bottom = page.evaluate("innerHeight + scrollY >= document.documentElement.scrollHeight - 4")
        unmoved_swipes = unmoved_swipes + 1 if after <= before else 0
        if at_bottom or unmoved_swipes == 3:
            break


def try_controls(page: Page, thumb: Thumb, output_dir: Path) -> tuple[dict, list[Path]]:
    """Press and swipe each control. Returns what it did and a screenshot of each opened state."""
    start_url = page.url
    page.evaluate("scrollTo({ top: 0, behavior: 'instant' })")
    page.wait_for_timeout(600)
    close_popups(page)
    found = page.evaluate(FIND_CONTROLS_JS)
    report = {"menu": None, "accordions": [], "tabs": [], "carousels": []}
    screenshots = []

    def stayed_on_page() -> bool:
        return page.url.split("#")[0] == start_url.split("#")[0]

    if found["menu"]:
        opened, screenshot = _press(page, "menu", "menu-open", output_dir)
        report["menu"] = opened
        if screenshot:
            screenshots.append(screenshot)
            _close_menu(page)

    for kind, limit in (("accordions", MAX_ACCORDIONS), ("tabs", MAX_TABS)):
        for name in found[kind][:limit]:
            if not stayed_on_page():
                return report, screenshots
            opened, screenshot = _press(page, name, name, output_dir)
            report[kind].append({"name": name, **opened})
            if screenshot:
                screenshots.append(screenshot)

    for name in found["carousels"][:MAX_CAROUSELS]:
        if not stayed_on_page():
            break
        carousel = _swipe_carousel(page, thumb, name)
        if carousel:
            report["carousels"].append({"name": name, **carousel})
    return report, screenshots


def _press(page: Page, name: str, phase: str, output_dir: Path) -> tuple[dict, Path | None]:
    control = page.locator(f'[data-factory-target="{name}"]').first
    try:
        close_popups(page)
        control.scroll_into_view_if_needed(timeout=2000)
        page.wait_for_timeout(500)
        set_phase(page, phase)
        control.tap(timeout=2000)
    except Exception as error:
        return {"pressed": False, "reason": str(error).splitlines()[0]}, None
    _wait_until_still(page)
    screenshot = output_dir / f"phone-{phase}.png"
    page.screenshot(path=str(screenshot))
    return {"pressed": True, "phase": phase}, screenshot


def _wait_until_still(page: Page) -> None:
    """A menu photographed halfway through its fade looks see-through, so wait for it to finish."""
    page.wait_for_timeout(SETTLE_MS)
    try:
        page.wait_for_function(
            "() => document.getAnimations().every(a => a.playState !== 'running'"
            " || a.effect?.getComputedTiming().endTime === Infinity)", timeout=MAX_SETTLE_MS,
        )
    except Exception:
        pass  # something keeps moving; the screenshot is still useful


def _close_menu(page: Page) -> None:
    set_phase(page, "menu-close")
    for close in (
        lambda: page.locator('[data-factory-target="menu"]').first.tap(timeout=1500),
        lambda: page.get_by_role("button", name="close").first.tap(timeout=1500),
        lambda: page.keyboard.press("Escape"),
    ):
        try:
            close()
            break
        except Exception:
            continue
    page.wait_for_timeout(SETTLE_MS)


def _swipe_carousel(page: Page, thumb: Thumb, name: str) -> dict | None:
    carousel = page.locator(f'[data-factory-target="{name}"]').first
    try:
        close_popups(page)
        carousel.scroll_into_view_if_needed(timeout=2000)
        page.wait_for_timeout(600)
        box = carousel.bounding_box()
        before = carousel.evaluate(DESCRIBE_CAROUSEL_JS)
        screen = page.viewport_size
        y = min(max(box["y"] + box["height"] / 2, 60), screen["height"] - 60)
        right, left = min(box["x"] + box["width"], screen["width"]) - 50, max(box["x"], 0) + 50
        set_phase(page, name)
        thumb.swipe((right, y), (left, y))
        page.wait_for_timeout(SETTLE_MS)
        after = carousel.evaluate(DESCRIBE_CAROUSEL_JS)
    except Exception as error:
        print(f"   {name}: could not swipe ({str(error).splitlines()[0]})")
        return None
    moved = before["first_slide_left_px"] - after["first_slide_left_px"]
    pitch = before["slide_width_px"] + before["gap_px"]
    before.pop("first_slide_left_px")
    return {**before, "phase": name, "one_swipe_moves_px": moved,
            "one_swipe_moves_slides": round(moved / pitch, 2) if pitch else None}
