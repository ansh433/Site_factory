"""Codex as Visual Director: screenshots and measurements in, sites/<name>/spec.md + queue row out.

Codex reads images, not video, so it gets the page as screen-by-screen screenshots
plus the measured layout, colours, typography and assets. Motion skips the spec: motion.json goes straight
to the build step. Rules for the spec live in system/gem.md.
"""

import re
import shutil
import subprocess
from pathlib import Path

from codex import codex_command
from record import Recording

REPO_ROOT = Path(__file__).resolve().parents[2]
QUEUE_PATH = REPO_ROOT / "queue.md"
SITES_DIR = REPO_ROOT / "sites"

SPEC_PATTERN = re.compile(r"===SPEC START===.*?===SPEC END===", re.S)


class SpecMissingError(Exception):
    """Codex's answer had no complete ===SPEC START=== ... ===SPEC END=== block."""


def write_spec(recording: Recording, url: str, note: str | None, raw_output_path: Path) -> str:
    """Ask Codex for a spec, save it with the measurements, queue it. Returns the site name."""
    raw_output_path.unlink(missing_ok=True)  # never mistake an earlier run's answer for this one
    command = codex_command(
        _request_text(recording, url, note),
        sandbox="read-only",
        images=recording.images,
        answer_path=raw_output_path,
    )
    subprocess.run(command, cwd=REPO_ROOT, check=True, stdin=subprocess.DEVNULL)

    answer = raw_output_path.read_text() if raw_output_path.exists() else ""
    spec_match = SPEC_PATTERN.search(answer)
    if not spec_match:
        raise SpecMissingError(f"no complete spec block; raw answer saved to {raw_output_path}")

    spec_text, name = _with_unique_name(spec_match.group(0))
    site_dir = SITES_DIR / name
    site_dir.mkdir(parents=True, exist_ok=True)
    (site_dir / "spec.md").write_text(spec_text + "\n")
    for measurement in (recording.phone_layout, recording.phone_design, recording.desktop_design,
                        recording.phone_assets, recording.phone_system, recording.motion):
        shutil.copy(measurement, site_dir / measurement.name)
    _add_queue_row(name)
    return name


def _request_text(recording: Recording, url: str, note: str | None) -> str:
    image_list = "\n".join(f"{i}. {path.stem}" for i, path in enumerate(recording.images, start=1))
    lines = [
        "Act as the Visual Director. Follow system/gem.md exactly. Do not edit any file and do not open the site.",
        "Your final message must be the complete spec, from ===SPEC START=== to ===SPEC END===, and nothing else.",
        "",
        "The phone version is the priority. Attached screenshots, in order (NN = scroll position, top to bottom):",
        image_list,
        "",
        "Read these measurements first; they are ground truth:",
        f"- {_relative(recording.phone_design)}: phone colours by visible area, fonts, every text style, buttons",
        f"- {_relative(recording.phone_assets)}: every image and video (R01, R02… match the asset sheets)",
        f"- {_relative(recording.phone_system)}: spacing, cards, badges, fields, buttons, section rhythm",
        f"- {_relative(recording.phone_layout)}: every phone section, the exact box and colours of each item",
        f"- {_relative(recording.desktop_design)}: the same colour and type measurements on desktop",
        "",
        f"URL: {url}",
    ]
    if note:
        lines.append(f"Notes: {note}")
    return "\n".join(lines)


def _relative(path: Path) -> str:
    return str(path.relative_to(REPO_ROOT))


def _with_unique_name(spec_text: str) -> tuple[str, str]:
    """Use the spec's own name; bump the -NN suffix if that folder already exists."""
    found = re.search(r"^name:\s*(\S+)", spec_text, re.M)
    proposed = _slugify(found.group(1)) if found else "site-01"
    base = re.sub(r"-\d+$", "", proposed)
    name, number = proposed, 1
    while (SITES_DIR / name).exists():
        number += 1
        name = f"{base}-{number:02d}"
    spec_text = re.sub(r"^name:.*$", f"name: {name}", spec_text, count=1, flags=re.M)
    return spec_text, name


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", text.lower()).strip("-") or "site-01"


def _add_queue_row(name: str) -> None:
    queue = QUEUE_PATH.read_text()
    if f"| {name} |" in queue:
        return
    QUEUE_PATH.write_text(queue.rstrip("\n") + f"\n| {name} | spec | codex |\n")
