"""Compare a built page with its reference at phone size: numbers first, then side-by-side pictures.

Runs on the laptop, because Codex's sandbox cannot open a browser. Free: no Codex tokens.
Text, brand colour and artwork are meant to differ, so they are not scored.
"""

import http.server
import json
import re
import shutil
import subprocess
import threading
from collections import defaultdict
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import Browser, sync_playwright

from record import record_phone

REPO_ROOT = Path(__file__).resolve().parents[2]
WORK_DIR = REPO_ROOT / ".work"
WEB_DIR = REPO_ROOT / "web"

SCREEN_HEIGHT = 844
MAX_PAIR_HEIGHT = 1700
MAX_PAIRS_FOR_CODEX = 14
HEIGHT_TOLERANCE = 0.08
COLOR_DISTANCE = 14
WEIGHTS = {"typography": 35, "colour": 25, "layout": 25, "details": 15}


class NotComparableError(Exception):
    """The reference recording or the built page is missing."""


@dataclass
class Comparison:
    score: int
    report_path: Path
    pair_images: list[Path]  # worst sections first


def compare_site(name: str) -> Comparison:
    site_dir = REPO_ROOT / "sites" / name
    if not (site_dir / "spec.md").exists():
        raise NotComparableError(f"there is no sites/{name}/ with a spec")
    reference_dir = _reference_dir(site_dir)
    page_file = site_dir / "page.txt"
    if not page_file.exists():
        raise NotComparableError(f"sites/{name}/page.txt is missing; it must hold the slug of the built theme page")
    slug = page_file.read_text().strip().strip("/")

    output_dir = WORK_DIR / f"compare-{name}"
    shutil.rmtree(output_dir, ignore_errors=True)
    built_dir = output_dir / "built"
    subprocess.run(["npm", "run", "build"], cwd=WEB_DIR, check=True, stdout=subprocess.DEVNULL)
    with _StaticServer(WEB_DIR / "out") as base_url:
        record_phone(f"{base_url}/{slug}/", built_dir)

    reference, built = _measurements(site_dir), _measurements(built_dir)
    sections = _compare_sections(reference["layout"], built["layout"])
    parts = {
        "typography": _compare_typography(reference["design"], built["design"]),
        "colour": _compare_colour(reference["design"], built["design"]),
        "layout": _layout_part(sections),
        "details": _compare_details(reference, built),
    }
    score = round(sum(WEIGHTS[part] * result[0] for part, result in parts.items()))
    pairs = _draw_pairs(sections, reference, built, reference_dir, built_dir, output_dir)
    report_path = output_dir / "report.md"
    report_path.write_text(_report(name, slug, score, parts, sections))
    return Comparison(score, report_path, pairs[:MAX_PAIRS_FOR_CODEX])


def _reference_dir(site_dir: Path) -> Path:
    spec = (site_dir / "spec.md").read_text()
    source = re.search(r"^source:\s*(\S+)", spec, re.M)
    domain = urlparse(source.group(1)).netloc.removeprefix("www.").replace(".", "-") if source else ""
    folder = WORK_DIR / domain
    if not domain or not (folder / "phone-01.png").exists():
        raise NotComparableError(f"no recording of the reference in .work/{domain}/")
    return folder


def _measurements(folder: Path) -> dict:
    return {part: json.loads((folder / f"{part}-phone.json").read_text()) for part in ("layout", "design", "system")}


# --- numbers -----------------------------------------------------------------------------------


def _percent(text: str) -> float:
    return float(text.rstrip("%"))


def _compare_typography(reference: dict, built: dict) -> tuple[float, list[str]]:
    matched = total = 0.0
    notes = []
    for style in reference["text_styles"]:
        share = _percent(style["share"])
        if share < 0.8:
            continue
        total += share
        if any(_same_text_style(style, other) for other in built["text_styles"]):
            matched += share
        else:
            notes.append(
                f"missing text style {style['size_px']}px / weight {style['weight']} / line {style['line_height']} /"
                f" tracking {style['tracking_em']}em (reference sections {style['sections']})"
            )
    score = matched / total if total else 0.0
    wanted, actual = reference["fonts"][0]["family"], built["fonts"][0]["family"] if built["fonts"] else "none"
    if _family_name(wanted) != _family_name(actual):
        notes.insert(0, f"main font is {actual}, the reference uses {wanted} (fine only if {wanted} is not free)")
        score *= 0.85
    return score, notes


def _family_name(family: str) -> str:
    return family.lower().removesuffix(" variable").strip()


def _same_text_style(a: dict, b: dict) -> bool:
    def close(key: str, tolerance: float) -> bool:
        if "normal" in (a[key], b[key]):
            return True
        return abs(float(a[key]) - float(b[key])) <= tolerance
    return close("size_px", 0.6) and close("weight", 60) and close("line_height", 0.06) and close("tracking_em", 0.012)


def _compare_colour(reference: dict, built: dict) -> tuple[float, list[str]]:
    """Neutral surfaces must match; the brand colour may differ but must fill a similar share."""
    wanted, actual = _surface_shares(reference), _surface_shares(built)
    overlap = 0.0
    notes = []
    unused = dict(actual)
    for color, share in sorted(wanted.items(), key=lambda item: -item[1]):
        close = [c for c in unused if _is_same_surface(c, color)]
        found = sum(unused.pop(c) for c in close)
        overlap += min(share, found)
        if abs(share - found) >= 4:
            notes.append(f"{color} fills {found:.0f}% of our page, {share:.0f}% of the reference")
    return overlap / (sum(wanted.values()) or 1), notes


def _surface_shares(design: dict) -> dict[str, float]:
    shares = defaultdict(float)
    for surface in design["colors"]["surfaces"]:
        color = surface["color"]
        kind = color if color.startswith("rgb") and not _is_vivid(color) else (
            "images and video" if color == "media" else "gradients" if color.startswith("gradient") else "brand colour")
        shares[kind] += _percent(surface["share_of_page"])
    return shares


def _channels(color: str) -> list[float]:
    return [float(n) for n in re.findall(r"[\d.]+", color)[:3]]


def _is_vivid(color: str) -> bool:
    channels = _channels(color)
    return max(channels) - min(channels) >= 40


def _is_same_surface(a: str, b: str) -> bool:
    if not (a.startswith("rgb") and b.startswith("rgb")):
        return a == b
    return max(abs(x - y) for x, y in zip(_channels(a), _channels(b))) <= COLOR_DISTANCE


@dataclass
class SectionPair:
    ref_orders: list[int]
    ref_top: int
    ref_height: int
    built_top: int | None
    built_height: int

    @property
    def difference(self) -> float:
        if self.built_top is None:
            return 1.0
        return abs(self.built_height - self.ref_height) / max(self.ref_height, 1)


def _compare_sections(reference: dict, built: dict) -> list[SectionPair]:
    """Built sections name the reference blocks they rebuild (data-ref-order, from "ref" in the recipe)."""
    ref_blocks = {block["order"]: block for block in reference["sections"]}
    built_groups = defaultdict(list)
    for block in built["sections"]:
        if block.get("ref"):
            built_groups[block["ref"]].append(block)

    pairs, covered = [], set()
    for ref, blocks in built_groups.items():
        orders = [n for n in (int(part) for part in re.findall(r"\d+", ref)) if n in ref_blocks]
        if not orders:
            continue
        covered.update(orders)
        ref_top, ref_height = _span([ref_blocks[n] for n in orders])
        built_top, built_height = _span(blocks)
        pairs.append(SectionPair(orders, ref_top, ref_height, built_top, built_height))
    pairs += [
        SectionPair([order], block["y"], block["h"], None, 0)
        for order, block in ref_blocks.items() if order not in covered
    ]
    return sorted(pairs, key=lambda pair: pair.ref_top)


def _span(blocks: list[dict]) -> tuple[int, int]:
    top = min(block["y"] for block in blocks)
    return top, max(block["y"] + block["h"] for block in blocks) - top


def _layout_part(sections: list[SectionPair]) -> tuple[float, list[str]]:
    total = sum(pair.ref_height for pair in sections) or 1
    score = sum(pair.ref_height * max(0.0, 1 - pair.difference) for pair in sections) / total
    notes = []
    for pair in sections:
        label = f"reference block {', '.join(map(str, pair.ref_orders))}"
        if pair.built_top is None:
            notes.append(f"{label}: not built (or its recipe entry has no \"ref\")")
        elif pair.difference > HEIGHT_TOLERANCE:
            notes.append(f"{label}: {pair.built_height}px tall, the reference is {pair.ref_height}px")
    return score, notes


def _compare_details(reference: dict, built: dict) -> tuple[float, list[str]]:
    checks = []
    wanted, actual = reference["system"]["spacing"], built["system"]["spacing"]
    checks.append(("side margin", wanted["side_margin_px"], actual["side_margin_px"], 2))
    for part, key in (("buttons", "height_px"), ("buttons", "radius"), ("cards", "radius")):
        checks.append((
            f"most-used {part[:-1]} {key.removesuffix('_px')}",
            _pixels(reference["system"][part], key), _pixels(built["system"][part], key), 2,
        ))
    checks = [check for check in checks if check[1] is not None]
    wrong = [
        f"{label} is {f'{ours:g}px' if ours is not None else 'missing'}, the reference uses {theirs:g}px"
        for label, theirs, ours, tolerance in checks if ours is None or abs(ours - theirs) > tolerance
    ]
    return 1 - len(wrong) / max(len(checks), 1), wrong


def _pixels(patterns: list[dict], key: str) -> float | None:
    values = [pattern[key] for pattern in patterns if key in pattern]
    number = re.match(r"[\d.]+", str(values[0])) if values else None
    return float(number.group()) if number else None


def _report(name: str, slug: str, score: int, parts: dict, sections: list[SectionPair]) -> str:
    lines = [f"# {name}: /{slug}/ compared with the reference at 390px", "", f"Overall: {score}/100", ""]
    for part, (value, notes) in parts.items():
        lines.append(f"## {part}: {value:.0%}")
        lines += [f"- {note}" for note in notes[:14]] or ["- matches"]
        lines.append("")
    return "\n".join(lines)


# --- pictures ----------------------------------------------------------------------------------


def _draw_pairs(sections, reference, built, reference_dir: Path, built_dir: Path, output_dir: Path) -> list[Path]:
    worst_first = sorted(sections, key=lambda pair: -pair.difference * pair.ref_height)
    paths = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for pair in worst_first:
                if pair.ref_height < 60:
                    continue
                path = output_dir / f"pair-{'-'.join(f'{n:02d}' for n in pair.ref_orders[:3])}.png"
                _draw_pair(browser, pair, reference, built, reference_dir, built_dir, path)
                paths.append(path)
        finally:
            browser.close()
    return paths


def _draw_pair(browser: Browser, pair: SectionPair, reference, built, reference_dir, built_dir, path: Path) -> None:
    height = min(MAX_PAIR_HEIGHT, max(pair.ref_height, pair.built_height))
    left = _strip(reference_dir, reference["layout"]["page_height"], pair.ref_top, min(height, pair.ref_height))
    right = (
        _strip(built_dir, built["layout"]["page_height"], pair.built_top, min(height, pair.built_height))
        if pair.built_top is not None else "<p>not built</p>"
    )
    html_path = path.with_suffix(".html")
    html_path.write_text(
        "<!doctype html><meta charset=utf-8><style>body{margin:0;background:#777;font:600 15px sans-serif;color:#fff}"
        "main{display:grid;grid-template-columns:390px 390px;gap:20px;padding:10px;align-items:start}"
        ".strip{position:relative;overflow:hidden;width:390px;margin-top:8px}.strip img{position:absolute;left:0;width:390px}</style>"
        f"<main><div>REFERENCE, block {', '.join(map(str, pair.ref_orders))}{left}</div><div>OURS{right}</div></main>"
    )
    page = browser.new_page(viewport={"width": 820, "height": 80})
    page.goto(html_path.resolve().as_uri())
    page.screenshot(path=str(path), full_page=True)
    page.close()
    html_path.unlink()


def _strip(folder: Path, page_height: int, top: int, height: int) -> str:
    """Rebuild one piece of the page from its screen-by-screen screenshots."""
    images = []
    screens = sorted(folder.glob("phone-[0-9][0-9].png"))
    for index, screen in enumerate(screens):
        screen_top = min(index * SCREEN_HEIGHT, max(page_height - SCREEN_HEIGHT, 0))
        if screen_top < top + height and screen_top + SCREEN_HEIGHT > top:
            images.append(f'<img src="{screen.resolve().as_uri()}" style="top:{screen_top - top}px">')
    return f'<div class="strip" style="height:{height}px">{"".join(images)}</div>'


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *arguments) -> None:
        pass


class _StaticServer:
    def __init__(self, folder: Path):
        self._server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(_QuietHandler, directory=str(folder)))

    def __enter__(self) -> str:
        threading.Thread(target=self._server.serve_forever, daemon=True).start()
        return f"http://127.0.0.1:{self._server.server_port}"

    def __exit__(self, *error) -> None:
        self._server.shutdown()
