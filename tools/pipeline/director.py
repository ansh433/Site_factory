"""Gemini as Visual Director: recordings in, sites/<name>/spec.md + queue row out.

Uses system/gem.md as the system instruction, so the Gem and the API
always follow the same rules. The File API takes files up to 2 GB on the
free tier, so recordings never need to be cut into chunks.
"""

import os
import re
import time
from pathlib import Path

from google import genai
from google.genai import types

REPO_ROOT = Path(__file__).resolve().parents[2]
GEM_PATH = REPO_ROOT / "system" / "gem.md"
QUEUE_PATH = REPO_ROOT / "queue.md"
SITES_DIR = REPO_ROOT / "sites"

DEFAULT_MODEL = "gemini-flash-latest"
MAX_OUTPUT_TOKENS = 32_768
MAX_CONTINUATIONS = 3  # if a spec is cut off, ask Gemini to carry on this many times
FILE_POLL_SECONDS = 3
SPEC_PATTERN = re.compile(r"===SPEC START===.*?===SPEC END===", re.S)


class SpecMissingError(Exception):
    """Gemini's answer had no complete ===SPEC START=== ... ===SPEC END=== block."""


def write_spec(recordings: dict[str, Path], url: str, note: str | None, raw_output_path: Path) -> str:
    """Ask Gemini for a spec, save it, queue it. Returns the site name."""
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    model = os.environ.get("GEMINI_MODEL", DEFAULT_MODEL)

    inputs = [
        _upload_and_wait(client, recordings["desktop_video"]),
        _upload_and_wait(client, recordings["phone_video"]),
        _upload_and_wait(client, recordings["desktop_screenshot"]),
        _upload_and_wait(client, recordings["phone_screenshot"]),
        _request_text(url, note, recordings.get("styles")),
    ]
    chat = client.chats.create(
        model=model,
        config=types.GenerateContentConfig(
            system_instruction=GEM_PATH.read_text(),
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
    )
    answer = _complete_answer(chat, inputs)
    raw_output_path.write_text(answer)  # kept locally for debugging a bad spec

    spec_match = SPEC_PATTERN.search(answer)
    if not spec_match:
        raise SpecMissingError(f"no complete spec block; raw answer saved to {raw_output_path}")

    spec_text, name = _with_unique_name(spec_match.group(0))
    site_dir = SITES_DIR / name
    site_dir.mkdir(parents=True, exist_ok=True)
    (site_dir / "spec.md").write_text(spec_text + "\n")
    _add_queue_row(name)
    return name


def _complete_answer(chat, inputs: list) -> str:
    """Send the request; if the answer stops before ===SPEC END===, ask it to continue."""
    answer = chat.send_message(inputs).text or ""
    for _ in range(MAX_CONTINUATIONS):
        if "===SPEC END===" in answer:
            break
        print("   spec was cut off, asking Gemini to continue...")
        answer += chat.send_message(
            "Continue exactly where you stopped. No repetition, no preamble."
        ).text or ""
    return answer


def _request_text(url: str, note: str | None, styles_path: Path | None) -> str:
    lines = [
        "Attached: (1) desktop recording 1440x900, (2) phone recording 390x844,",
        "(3) desktop full-page screenshot, (4) phone full-page screenshot. Same site.",
        f"URL: {url}",
    ]
    if note:
        lines.append(f"Notes: {note}")
    if styles_path and styles_path.exists():
        lines += ["", "MEASURED STYLES (desktop, from the live CSS):", styles_path.read_text()]
    return "\n".join(lines)


def _upload_and_wait(client: genai.Client, path: Path):
    uploaded = client.files.upload(file=str(path))
    while uploaded.state.name == "PROCESSING":
        time.sleep(FILE_POLL_SECONDS)
        uploaded = client.files.get(name=uploaded.name)
    if uploaded.state.name != "ACTIVE":
        raise RuntimeError(f"Gemini could not process {path.name}: {uploaded.state.name}")
    return uploaded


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
