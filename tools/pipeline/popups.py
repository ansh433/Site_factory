"""Close whatever covers the page: cookie banners, offers, newsletter popups.

They hide the design in every screenshot and swallow every tap. Popups are left out of the spec on purpose.
"""

from playwright.sync_api import Page

COOKIE_BUTTON_LABELS = ["Accept all", "Accept", "I agree", "Agree", "Got it", "Allow all"]
MAX_ROUNDS = 3  # closing one popup sometimes reveals another
CLOSE_ANIMATION_MS = 450

# Marks the close button of the popup in front with data-factory-close.
FIND_POPUP_JS = r"""
() => {
  document.querySelectorAll('[data-factory-close]').forEach(el => delete el.dataset.factoryClose);
  const visible = (el) => {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    return b.width > 0 && b.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05;
  };
  const inFront = document.elementFromPoint(innerWidth / 2, innerHeight / 2);
  const dialogs = [...document.querySelectorAll('dialog[open], [role=dialog], [role=alertdialog], [aria-modal=true]')].filter(visible);
  const dialog = dialogs.find(el => el.contains(inFront)) || dialogs.find(el => el.matches('dialog[open]'));

  // Popups without dialog markup: a fixed layer over the middle of the screen.
  let layer = null;
  for (let el = inFront; !dialog && el && el !== document.body; el = el.parentElement) {
    if (getComputedStyle(el).position === 'fixed' && !el.closest('header, nav')) layer = el;
  }
  const popup = dialog || layer;
  if (!popup) return null;

  const saysClose = /^(close|dismiss|no,? thanks?|maybe later|not now|later|skip|continue without.*|×|✕|✖|x)$/i;
  const names = (el) => [el.getAttribute('aria-label'), el.getAttribute('title'), el.textContent].map(t => (t || '').trim());
  const buttons = [...popup.querySelectorAll('button, [role=button], a[href^="#"], a:not([href])')].filter(visible);
  const close = buttons.find(el => names(el).some(n => saysClose.test(n)))
    || buttons.find(el => /close|dismiss/i.test(names(el)[0] + ' ' + (el.getAttribute('class') || '')));
  if (close) close.dataset.factoryClose = '';
  // A fixed layer with no close button may be the page itself (smooth-scroll wrappers), so leave it alone.
  return dialog ? { kind: 'dialog', hasClose: !!close } : close ? { kind: 'layer', hasClose: true } : null;
}
"""

HIDE_DIALOGS_JS = r"""
() => {
  for (const el of document.querySelectorAll('dialog[open]')) el.close();
  for (const el of document.querySelectorAll('[role=dialog], [role=alertdialog], [aria-modal=true]')) {
    if (el.getBoundingClientRect().height > 0) el.style.setProperty('display', 'none', 'important');
  }
  for (const el of [document.documentElement, document.body]) el.style.removeProperty('overflow');
}
"""


def accept_cookies(page: Page) -> None:
    for label in COOKIE_BUTTON_LABELS:
        button = page.get_by_role("button", name=label, exact=False).first
        try:
            if button.is_visible(timeout=500):
                button.click(timeout=1000)
                return
        except Exception:
            continue


def close_popups(page: Page) -> bool:
    """Returns True if something was closed."""
    closed_any = False
    for _ in range(MAX_ROUNDS):
        popup = page.evaluate(FIND_POPUP_JS)
        if not popup:
            break
        if popup["hasClose"]:
            try:
                page.locator("[data-factory-close]").first.click(timeout=1500)
            except Exception:
                page.keyboard.press("Escape")
        else:
            page.keyboard.press("Escape")
        page.wait_for_timeout(CLOSE_ANIMATION_MS)
        still_open = page.evaluate(FIND_POPUP_JS)
        if still_open and still_open["kind"] == "dialog":
            page.evaluate(HIDE_DIALOGS_JS)
        closed_any = True
    return closed_any
