"""Measure how a page moves, so the builder copies timings instead of guessing them.

Two sources, because sites animate in two ways:
  - browser animations (CSS transitions, CSS keyframes, WAAPI): exact values
  - script-driven inline styles (GSAP, Motion transforms, sliders): sampled every
    frame, then fitted to a duration and easing; those values are marked with "~"

Not covered: canvas/WebGL, video, and libraries that animate through CSS variables.
"""

import re
from collections import defaultdict
from statistics import median

from playwright.sync_api import Page

FRAME_MS = 1000 / 60
FRAME_GAP_MS = 120  # a longer pause than this splits two movements of one element
MIN_SAMPLES = 4
MIN_SCROLL_LINKED_PX = 40
MIN_SCROLL_CORRELATION = 0.93
MAX_CHANGE_WHILE_STILL = 0.15  # a scroll effect may settle a little after the finger stops
STILL_AFTER_MS = 60
MAX_KEYFRAMES_LISTED = 8
MAX_MOVEMENTS_PER_PHASE = 150
LOOP_MIN_MS = 4000
LOOP_MIN_REPEATS = 4
SAME_START_MS = 25
PAGE_PHASES = ("load", "scroll")  # everything else is one press or swipe

# Installed before the page's own scripts. Never records page text.
MOTION_PROBE_JS = r"""
(() => {
  if (window.__motionProbe) return;
  const TRACKED = ['transform', 'translate', 'scale', 'rotate', 'opacity', 'filter', 'clip-path',
                   'height', 'width', 'top', 'left', 'stroke-dashoffset'];
  const probe = window.__motionProbe = { phase: 'load', animations: [], samples: [] };
  const seenAnimations = new WeakSet();
  const elementIds = new WeakMap();
  const elements = probe.elements = [];

  const pathOf = (el) => {
    const parts = [];
    for (let node = el; node && node !== document.body && node.nodeType === 1; node = node.parentElement) {
      const tag = node.tagName.toLowerCase();
      const twins = node.parentElement ? [...node.parentElement.children].filter(s => s.tagName === node.tagName) : [];
      parts.unshift(twins.length > 1 ? `${tag}[${twins.indexOf(node) + 1}]` : tag);
    }
    return parts.length > 6 ? [...parts.slice(0, 3), '…', ...parts.slice(-3)].join(' > ') : parts.join(' > ');
  };
  const idOf = (el) => {
    if (!elementIds.has(el)) {
      const box = el.getBoundingClientRect();
      elementIds.set(el, elements.length);
      elements.push({ path: pathOf(el), page_y: Math.round(box.top + scrollY),
                      size: `${Math.round(box.width)}x${Math.round(box.height)}` });
    }
    return elementIds.get(el);
  };
  const screenTop = (el) => Math.round(100 * el.getBoundingClientRect().top / innerHeight) || 0;

  const recordAnimation = (animation) => {
    seenAnimations.add(animation);
    const effect = animation.effect;
    if (!effect || !effect.target) return;
    const timing = effect.getTiming();
    const frames = effect.getKeyframes();
    const skip = ['offset', 'computedOffset', 'easing', 'composite'];
    const props = [...new Set(frames.flatMap(f => Object.keys(f)))].filter(k => !skip.includes(k));
    const first = frames[0] || {};
    const frameEasing = first.easing && first.easing !== 'linear' ? first.easing : null;
    probe.animations.push({
      phase: probe.phase, at: performance.now(), element: idOf(effect.target),
      pseudo: effect.pseudoElement || null, kind: animation.constructor.name,
      props, frames: props.map(p => frames.map(f => f[p] ?? null).filter(v => v !== null)), steps: frames.length,
      offsets: frames.map(f => +f.computedOffset.toFixed(3)),
      duration: typeof timing.duration === 'number' ? timing.duration : null,
      delay: timing.delay, easing: timing.easing !== 'linear' ? timing.easing : (frameEasing || 'linear'),
      loops: timing.iterations === Infinity, direction: timing.direction,
      scroll_driven: !!animation.timeline && animation.timeline !== document.timeline,
      screen_top: screenTop(effect.target),
    });
  };

  const dirty = new Map();  // element → its style just before this frame changed it
  const scratch = document.createElement('i');
  const trackedValues = (style) => {
    const values = {};
    for (const prop of TRACKED) { const v = style.getPropertyValue(prop); if (v) values[prop] = v; }
    return values;
  };
  const tick = () => {
    for (const animation of document.getAnimations()) if (!seenAnimations.has(animation)) recordAnimation(animation);
    for (const [el, oldStyle] of dirty) {
      if (!el.isConnected) continue;
      const values = trackedValues(el.style);
      if (Object.keys(values).length) {
        scratch.style.cssText = oldStyle || '';
        probe.samples.push([probe.phase, performance.now(), scrollY, idOf(el), values, screenTop(el), trackedValues(scratch.style)]);
      }
    }
    dirty.clear();
    requestAnimationFrame(tick);
  };
  new MutationObserver((changes) => { for (const c of changes) if (!dirty.has(c.target)) dirty.set(c.target, c.oldValue); })
    .observe(document, { subtree: true, attributes: true, attributeFilter: ['style'], attributeOldValue: true });
  requestAnimationFrame(tick);
})();
"""

EASINGS = {
    "linear": (0, 0, 1, 1),
    "ease": (0.25, 0.1, 0.25, 1),
    "ease-in": (0.42, 0, 1, 1),
    "ease-out": (0, 0, 0.58, 1),
    "ease-in-out": (0.42, 0, 0.58, 1),
    "cubic-bezier(0.5, 1, 0.89, 1)": (0.5, 1, 0.89, 1),
    "cubic-bezier(0.33, 1, 0.68, 1)": (0.33, 1, 0.68, 1),
    "cubic-bezier(0.25, 1, 0.5, 1)": (0.25, 1, 0.5, 1),
    "cubic-bezier(0.22, 1, 0.36, 1)": (0.22, 1, 0.36, 1),
    "cubic-bezier(0.16, 1, 0.3, 1)": (0.16, 1, 0.3, 1),
    "cubic-bezier(0.65, 0, 0.35, 1)": (0.65, 0, 0.35, 1),
    "cubic-bezier(0.76, 0, 0.24, 1)": (0.76, 0, 0.24, 1),
}


def set_phase(page: Page, phase: str) -> None:
    page.evaluate("phase => { window.__motionProbe.phase = phase }", phase)


def read_motion(page: Page) -> dict[str, list[dict]]:
    """Everything that moved so far, grouped by what triggered it."""
    raw = page.evaluate(
        "() => { const { animations, samples, elements } = window.__motionProbe;"
        " return { animations, samples, elements } }"
    )
    exact = [m for m in (_from_animation(a, raw["elements"]) for a in raw["animations"]) if m["changes"]]
    already_exact = {(m["phase"], m["element"], prop) for m in exact for prop in m["changes"]}
    sampled = [
        m for m in _from_samples(raw["samples"], raw["elements"])
        if not any((m["phase"], m["element"], prop) in already_exact for prop in m["changes"])
    ]
    movements = _without_background_motion(exact + sampled)

    by_phase = defaultdict(list)
    for movement in _merge_siblings(_agree_with_siblings(_merge_properties(movements))):
        by_phase[movement.pop("phase")].append(movement)
    return {phase: found[:MAX_MOVEMENTS_PER_PHASE] for phase, found in by_phase.items()}


def _from_animation(animation: dict, elements: list[dict]) -> dict:
    element = elements[animation["element"]]
    duration = animation["duration"]
    return {
        "phase": animation["phase"],
        "element": element["path"] + (animation["pseudo"] or ""),
        "page_y": element["page_y"], "size": element["size"],
        "changes": {
            prop: " → ".join(values[:MAX_KEYFRAMES_LISTED])
            for prop, values in zip(animation["props"], animation["frames"])
            if len(set(values)) > 1
        },
        **({"keyframe_offsets": animation["offsets"][:MAX_KEYFRAMES_LISTED]} if animation["steps"] > 2 else {}),
        "duration_ms": round(duration) if duration is not None else None,
        "easing": animation["easing"],
        "loops": animation["loops"],
        "direction": animation["direction"],
        "behaviour": _animation_behaviour(animation),
        "starts_when_top_at": f"{animation['screen_top']}% of screen",
        "source": "exact",
        "_start": animation["at"] + animation["delay"],
        "_delay": animation["delay"],
    }


def _animation_behaviour(animation: dict) -> str:
    if animation["scroll_driven"]:
        return "scroll-linked"
    return "loops" if animation["loops"] else "plays once triggered"


def _without_background_motion(movements: list[dict]) -> list[dict]:
    """A marquee keeps running while we press the menu; list it once, not under every press."""
    seen = defaultdict(int)
    looping = set()
    for m in movements:
        key = (m["element"], tuple(m["changes"]))
        if m["phase"] in PAGE_PHASES:
            seen[key] += 1
            if m["behaviour"] == "loops" or seen[key] >= LOOP_MIN_REPEATS:
                looping.add(key)
    return [m for m in movements if m["phase"] in PAGE_PHASES or (m["element"], tuple(m["changes"])) not in looping]


def _merge_properties(movements: list[dict]) -> list[dict]:
    """Opacity and transform that move together become one entry."""
    merged = []
    for movement in sorted(movements, key=lambda m: m["_start"]):
        partner = next((
            m for m in reversed(merged)
            if movement["_start"] - m["_start"] <= SAME_START_MS
            and all(m.get(k) == movement.get(k) for k in ("phase", "element", "duration_ms", "easing", "behaviour", "source", "from_scroll_y", "to_scroll_y"))
            and not set(m["changes"]) & set(movement["changes"])
        ), None)
        if partner:
            partner["changes"].update(movement["changes"])
        else:
            merged.append(movement)
    return merged


def _from_samples(samples: list, elements: list[dict]) -> list[dict]:
    series = defaultdict(list)
    for phase, at, scroll_y, element_id, values, screen_top, before in samples:
        for prop, value in values.items():
            points = series[(phase, element_id, prop)]
            starts_moving = not points or at - points[-1][0] > FRAME_GAP_MS
            if starts_moving and prop in before:  # the resting value, one frame before the first change
                points.append((at - FRAME_MS, scroll_y, before[prop], screen_top))
            points.append((at, scroll_y, value, screen_top))

    movements = []
    for (phase, element_id, prop), points in series.items():
        element = elements[element_id]
        segments = [s for s in _split_at_pauses(points) if len(s) >= MIN_SAMPLES]
        described = [d for d in (_describe_segment(prop, s) for s in segments) if d]
        linked = [d for d in described if d["behaviour"] == "scroll-linked"]
        if linked:  # one scroll effect, cut into pieces by pauses between swipes
            described = []  # leftovers are the same effect during a short scroll
            described.append({**linked[0], "changes": {prop: _range_text(linked)}, "to_scroll_y": linked[-1]["to_scroll_y"]})
        for movement in described:
            movements.append({
                "phase": phase, "element": element["path"],
                "page_y": element["page_y"], "size": element["size"], **movement,
            })
    return movements


def _split_at_pauses(points: list[tuple]) -> list[list[tuple]]:
    segments, current = [], [points[0]]
    for point in points[1:]:
        if point[0] - current[-1][0] > FRAME_GAP_MS:
            segments.append(current)
            current = []
        current.append(point)
    return segments + [current]


def _describe_segment(prop: str, segment: list[tuple]) -> dict | None:
    numbers = [_numbers(value) for _, _, value, _ in segment]
    # Values can change shape mid-way ("none" → "translateY(0px)"); compare only the common shape.
    width = max((len(n) for n in numbers), default=0)
    kept = [(point, n) for point, n in zip(segment, numbers) if len(n) == width and width]
    if len(kept) < MIN_SAMPLES:
        return None
    moving = max(range(width), key=lambda i: max(n[i] for _, n in kept) - min(n[i] for _, n in kept))
    values = [n[moving] for _, n in kept]
    if max(values) - min(values) < 0.01:
        return None

    times = [point[0] for point, _ in kept]
    scrolls = [point[1] for point, _ in kept]
    duration = times[-1] - times[0]
    first, last = kept[0][0][2], kept[-1][0][2]
    movement = {
        "changes": {prop: f"{_tidy(first)} → {_tidy(last)}"},
        "starts_when_top_at": f"{kept[0][0][3]}% of screen",
        "source": "~ sampled",
        "_start": times[0], "_delay": 0,
    }

    travelled = max(scrolls) - min(scrolls)
    if (
        travelled >= MIN_SCROLL_LINKED_PX
        and abs(_correlation(scrolls, values)) > MIN_SCROLL_CORRELATION
        and _share_changed_while_still(times, scrolls, values) < MAX_CHANGE_WHILE_STILL
    ):
        return {**movement, "behaviour": "scroll-linked", "from_scroll_y": round(scrolls[0]), "to_scroll_y": round(scrolls[-1])}

    change = values[-1] - values[0]
    span = max(values) - min(values)
    steps = [b - a for a, b in zip(values, values[1:])]
    jumps_back = [t for t, step in zip(times[1:], steps) if abs(step) > 0.5 * span]
    returns_to_start = abs(change) < 0.1 * span
    if jumps_back or returns_to_start or duration > LOOP_MIN_MS:
        speeds = [step / (b - a) * 1000 for step, a, b in zip(steps, times, times[1:]) if b > a]
        loop = {**movement, "behaviour": "loops", "speed_per_second": round(median(speeds), 3)}
        if len(jumps_back) > 1:
            loop["cycle_ms"] = round(median(b - a for a, b in zip(jumps_back, jumps_back[1:])))
        return loop

    progress = [(v - values[0]) / change for v in values]
    elapsed = [(t - times[0]) / duration for t in times]
    overshoot = max(progress) - 1
    easing = f"~ spring, {overshoot:.0%} overshoot" if overshoot > 0.02 else f"~ {_closest_easing(elapsed, progress)}"
    return {**movement, "behaviour": "plays once triggered", "duration_ms": round(duration / 10) * 10, "easing": easing}


def _agree_with_siblings(movements: list[dict]) -> list[dict]:
    """When most of a family is scroll-linked, one member read as a timed animation is a misreading."""
    families = defaultdict(list)
    for m in movements:
        families[(m["phase"], _family(m["element"]), tuple(sorted(m["changes"])))].append(m)
    kept = []
    for family in families.values():
        linked = [m for m in family if m["behaviour"] == "scroll-linked"]
        mostly_linked = len(linked) >= 3 and len(linked) > len(family) / 2
        kept += linked if mostly_linked else family
    return kept


def _merge_siblings(movements: list[dict]) -> list[dict]:
    """Fold a staggered list of identical siblings into one entry with a count and stagger."""
    groups = defaultdict(list)
    for movement in movements:
        exact = movement["source"] == "exact"
        duration = movement.get("duration_ms") or 0
        groups[(
            movement["phase"], _family(movement["element"]), movement["behaviour"], movement["source"],
            tuple(sorted(movement["changes"].items() if exact else movement["changes"])),
            duration if exact else round(duration / 100), movement.get("easing") if exact else None,
        )].append(movement)

    merged = []
    for group in groups.values():
        group.sort(key=lambda m: m["_start"])
        entry = dict(group[0])
        starts = [m["_start"] for m in group]
        distinct = {m["element"] for m in group}
        if len(distinct) > 1:
            entry["siblings"] = len(distinct)
            if entry["behaviour"] == "scroll-linked":
                positions = sorted(m["from_scroll_y"] for m in group)
                entry["stagger_scroll_px"] = round(median(b - a for a, b in zip(positions, positions[1:])))
                entry["last_ends_at_scroll_y"] = max(m["to_scroll_y"] for m in group)
            else:
                entry["stagger_ms"] = round(median(b - a for a, b in zip(starts, starts[1:])))
        if len(group) > len(distinct):
            entry["times_seen"] = len(group)
            if len(group) >= LOOP_MIN_REPEATS * len(distinct) and entry["behaviour"] == "plays once triggered":
                entry["behaviour"] = "repeats"
        entry["delay_ms"] = round(entry.pop("_delay"))
        entry["_start"] = starts[0]
        merged.append(entry)

    merged.sort(key=lambda m: m["_start"])
    for entry in merged:
        entry.pop("_start")
    return merged


def _family(path: str) -> str:
    """The path without positions on its last two levels, so "p > span[3] > span" matches its neighbours."""
    levels = path.split(" > ")
    return " > ".join(levels[:-2] + [re.sub(r"\[\d+\]", "", level) for level in levels[-2:]])


def _share_changed_while_still(times: list[float], scrolls: list[float], values: list[float]) -> float:
    total = still = 0.0
    last_scroll_at = times[0]
    for i in range(1, len(values)):
        if abs(scrolls[i] - scrolls[i - 1]) > 0.5:
            last_scroll_at = times[i]
        change = abs(values[i] - values[i - 1])
        total += change
        if times[i] - last_scroll_at > STILL_AFTER_MS:
            still += change
    return still / total if total else 0.0


def _numbers(value: str) -> list[float]:
    without_names = re.sub(r"translate3d|scale3d|rotate3d|matrix3d", "", value)
    return [float(n) for n in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", without_names)]


def _tidy(value: str) -> str:
    """"translateY(1.1e-06px)" → "translateY(0px)"."""
    return re.sub(r"(?<![a-z\d.])-?\d*\.?\d+(?:e-?\d+)?", lambda n: f"{round(float(n.group()), 2) + 0.0:g}", value)


def _range_text(linked: list[dict]) -> str:
    start = next(iter(linked[0]["changes"].values())).split(" → ")[0]
    end = next(iter(linked[-1]["changes"].values())).split(" → ")[1]
    return f"{start} → {end}"


def _correlation(xs: list[float], ys: list[float]) -> float:
    mean_x, mean_y = sum(xs) / len(xs), sum(ys) / len(ys)
    covariance = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    spread = (sum((x - mean_x) ** 2 for x in xs) * sum((y - mean_y) ** 2 for y in ys)) ** 0.5
    return covariance / spread if spread else 0.0


def _closest_easing(elapsed: list[float], progress: list[float]) -> str:
    def error(curve: tuple) -> float:
        return sum((_bezier(curve, t) - p) ** 2 for t, p in zip(elapsed, progress))
    return min(EASINGS, key=lambda name: error(EASINGS[name]))


def _bezier(curve: tuple, x: float) -> float:
    x1, y1, x2, y2 = curve
    low, high = 0.0, 1.0
    for _ in range(24):
        t = (low + high) / 2
        if 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t**2 * x2 + t**3 < x:
            low = t
        else:
            high = t
    return 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t**2 * y2 + t**3
