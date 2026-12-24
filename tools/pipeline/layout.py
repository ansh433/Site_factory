"""Measure the phone layout: every section, and the exact box of each thing inside it.

Text is recorded as length and line count only, so no reference copy enters the repo.
"""

from playwright.sync_api import Page

MAX_ITEMS_PER_SECTION = 140

MEASURE_LAYOUT_JS = r"""
(maxItems) => {
  const boxOf = (el) => {
    const b = el.getBoundingClientRect();
    return { x: Math.round(b.left), y: Math.round(b.top + scrollY), w: Math.round(b.width), h: Math.round(b.height) };
  };
  const visible = (el) => {
    const b = el.getBoundingClientRect(), s = getComputedStyle(el);
    return b.width > 1 && b.height > 1 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const compact = (o) => Object.fromEntries(Object.entries(o).filter(([, v]) =>
    v && v !== 'none' && v !== 'normal' && v !== '0px' && v !== 'rgba(0, 0, 0, 0)' && v !== 'static'));

  // Elements with display: contents (Astro islands, some React wrappers) have no box; use what is inside them.
  const childrenOf = (el) => [...el.children].flatMap(k => getComputedStyle(k).display === 'contents' ? childrenOf(k) : [k]);

  // Walk down through page wrappers until the children are the real sections.
  const split = (el, depth = 0) => {
    const kids = childrenOf(el).filter(k => visible(k) && !['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(k.tagName));
    const isSection = ['HEADER', 'FOOTER', 'SECTION', 'NAV'].includes(el.tagName);
    const isPageWrapper = !isSection && depth < 7 && el.getBoundingClientRect().height > innerHeight * 1.6
      && kids.some(k => k.getBoundingClientRect().width > innerWidth * 0.9);
    return isPageWrapper ? kids.flatMap(k => split(k, depth + 1)) : [el];
  };
  const sections = split(document.body).filter(el => {
    const b = el.getBoundingClientRect();
    const isOffscreenDrawer = b.left >= innerWidth || b.right <= 0;
    return el !== document.body && b.height > 24 && !isOffscreenDrawer;
  });

  const describe = (el) => {
    const s = getComputedStyle(el);
    const ownText = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').trim();
    const tag = el.tagName.toLowerCase();
    const isMedia = ['img', 'video', 'svg', 'canvas', 'iframe', 'picture'].includes(tag);
    const isControl = ['button', 'input', 'select', 'textarea'].includes(tag) || el.getAttribute('role') === 'button';
    const isPanel = s.backgroundColor !== 'rgba(0, 0, 0, 0)' || s.backgroundImage !== 'none' || parseFloat(s.borderTopWidth) > 0;
    if (!ownText && !isMedia && !isControl && !isPanel) return null;
    const lineHeight = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2;
    const innerHeightPx = el.clientHeight - parseFloat(s.paddingTop) - parseFloat(s.paddingBottom);
    return {
      kind: isMedia ? tag : isControl ? 'control' : ownText ? 'text' : 'panel', tag, ...boxOf(el),
      ...(ownText && { chars: ownText.length, lines: lineHeight > 0 ? Math.max(1, Math.round(innerHeightPx / lineHeight)) : 0,
        font: `${s.fontWeight} ${s.fontSize}/${s.lineHeight}`, align: s.textAlign,
        ...compact({ tracking: s.letterSpacing, case: s.textTransform }) }),
      ...compact({ radius: s.borderRadius, padding: s.padding, shadow: s.boxShadow, position: s.position,
        border: parseFloat(s.borderTopWidth) > 0 ? `${s.borderTopWidth} ${s.borderTopStyle}` : '',
        fit: isMedia ? s.objectFit : '' }),
    };
  };

  return {
    screen: { w: innerWidth, h: innerHeight }, page_height: document.documentElement.scrollHeight,
    sections: sections.map((el, i) => {
      const s = getComputedStyle(el);
      const items = [...el.querySelectorAll('*')].filter(k => visible(k) && !k.closest('svg svg, svg > *'));
      const described = items.map(describe).filter(Boolean);
      return { order: i + 1, tag: el.tagName.toLowerCase(), ...boxOf(el),
        ...compact({ position: s.position, padding: s.padding, display: s.display, gap: s.gap }),
        items: described.slice(0, maxItems), ...(described.length > maxItems && { items_left_out: described.length - maxItems }) };
    }),
  };
}
"""


def measure_layout(page: Page) -> dict:
    return page.evaluate(MEASURE_LAYOUT_JS, MAX_ITEMS_PER_SECTION)
