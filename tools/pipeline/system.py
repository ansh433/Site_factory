"""Find the design system behind a page: its spacing, cards, badges, fields and section rhythm.

Works from the layout and design measurements, so it needs no extra visit to the site.
The builder turns this into a token set and the kit in web/src/components/kit.tsx.
"""

from collections import Counter, defaultdict

MIN_CARD_WIDTH, MIN_CARD_HEIGHT = 120, 60
MIN_BADGE_WIDTH, MIN_BADGE_HEIGHT, MAX_BADGE_HEIGHT = 28, 16, 38
MAX_PATTERNS = 8
BASE_UNITS = (8, 4)

LOOK = ("background", "radius", "border", "shadow", "padding")


def describe_system(layout: dict, design: dict) -> dict:
    sections = layout["sections"]
    items = [(section["order"], item) for section in sections for item in section["items"]]
    return {
        "spacing": _spacing(sections, items, layout["screen"]["w"]),
        "cards": _patterns(items, _is_card),
        "badges": _patterns(items, _is_badge, also=("font", "color", "h")),
        "fields": _patterns(items, _is_field, also=("font", "color", "h")),
        "buttons": design["buttons"],
        "section_rhythm": [
            {key: section[key] for key in ("order", "tag", "h", "background", "padding") if key in section}
            for section in sections
        ],
    }


def _spacing(sections: list[dict], items: list[tuple[int, dict]], screen_width: int) -> dict:
    left_edges = Counter(item["x"] for _, item in items if 0 < item["x"] < screen_width / 4 and item["w"] > 60)
    paddings = [_box_sides(section.get("padding", "")) for section in sections]
    gaps = Counter(section["gap"] for section in sections if section.get("gap"))
    vertical_gaps = _gaps_between_neighbours(items)
    lengths = [n for sides in paddings for n in sides if n] + list(vertical_gaps.elements())
    return {
        "side_margin_px": left_edges.most_common(1)[0][0] if left_edges else None,
        "section_padding_top_bottom_px": [
            {"top": top, "bottom": bottom, "sections": count}
            for (top, bottom), count in Counter((s[0], s[2]) for s in paddings if s[0] or s[2]).most_common(5)
        ],
        "gaps_between_items_px": [{"px": px, "uses": uses} for px, uses in vertical_gaps.most_common(8)],
        "section_gaps": [{"gap": gap, "uses": uses} for gap, uses in gaps.most_common(4)],
        "base_unit_px": _base_unit(lengths),
    }


def _gaps_between_neighbours(items: list[tuple[int, dict]]) -> Counter:
    """Vertical space between items stacked directly under each other in the same column."""
    by_column = defaultdict(list)
    for section, item in items:
        by_column[(section, item["x"])].append(item)
    gaps = Counter()
    for column in by_column.values():
        column.sort(key=lambda i: i["y"])
        for above, below in zip(column, column[1:]):
            gap = below["y"] - (above["y"] + above["h"])
            if 4 <= gap <= 120:
                gaps[gap] += 1
    return gaps


def _base_unit(lengths: list[float]) -> int | None:
    for unit in BASE_UNITS:
        if lengths and sum(1 for n in lengths if n % unit == 0) / len(lengths) >= 0.6:
            return unit
    return None


def _box_sides(padding: str) -> list[int]:
    """CSS shorthand "56px 16px 0px" as [top, right, bottom, left]."""
    values = [round(float(part.removesuffix("px"))) for part in padding.split() if part.endswith("px")]
    if not values:
        return [0, 0, 0, 0]
    top = values[0]
    right = values[1] if len(values) > 1 else top
    bottom = values[2] if len(values) > 2 else top
    left = values[3] if len(values) > 3 else right
    return [top, right, bottom, left]


def _is_card(item: dict) -> bool:
    has_look = any(item.get(key) for key in ("background", "border", "shadow"))
    return has_look and item["kind"] == "panel" and item["w"] >= MIN_CARD_WIDTH and item["h"] >= MIN_CARD_HEIGHT


def _is_badge(item: dict) -> bool:
    has_shape = item.get("background") or (item.get("border") and item.get("radius"))
    return bool(item["kind"] == "text" and has_shape
                and item["w"] >= MIN_BADGE_WIDTH and MIN_BADGE_HEIGHT <= item["h"] <= MAX_BADGE_HEIGHT and item.get("chars", 0) <= 32)


def _is_field(item: dict) -> bool:
    return item["tag"] in ("input", "textarea", "select")


def _patterns(items: list[tuple[int, dict]], belongs, also: tuple = ()) -> list[dict]:
    """Group items that look the same; the biggest group is the site's standard version."""
    groups = defaultdict(list)
    for section, item in items:
        if belongs(item):
            groups[tuple((key, item[key]) for key in LOOK + also if key in item)].append((section, item))
    ranked = sorted(groups.items(), key=lambda g: (-len(g[1]), -g[1][0][1]["w"] * g[1][0][1]["h"]))
    return [
        {**dict(look), "uses": len(members), "sections": sorted({s for s, _ in members}),
         "example_size": f"{members[0][1]['w']}x{members[0][1]['h']}"}
        for look, members in ranked[:MAX_PATTERNS]
    ]
