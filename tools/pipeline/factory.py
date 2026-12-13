"""Site factory, end to end: URLs in urls.txt -> built demos pushed to main.

    python3 tools/pipeline/factory.py            # full run
    python3 tools/pipeline/factory.py --no-push  # everything except git commit + push
    python3 tools/pipeline/factory.py --specs-only

Steps per run:
  1. Record every new URL in urls.txt (desktop + phone video, full-page screenshots).
  2. Gemini (system/gem.md) writes sites/<name>/spec.md and adds a queue row.
  3. codex exec "run queue"   -> images      (spec -> assets)
  4. codex exec "build queue" -> web/ demos  (assets -> built)
  5. git commit + push to main.
Processed lines in urls.txt are marked "# done <date> -> <name>".
"""

import argparse
import os
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from director import write_spec
from record import record_site

REPO_ROOT = Path(__file__).resolve().parents[2]
URLS_PATH = REPO_ROOT / "urls.txt"
WORK_DIR = REPO_ROOT / ".work"  # recordings and raw Gemini answers; git-ignored

CODEX_PROMPTS = [
    "Read AGENTS.md and system/lessons.md. run queue",
    "Read AGENTS.md and system/lessons.md. build queue. "
    "When done, run `npm run build` in web/ and fix every error until it passes.",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--specs-only", action="store_true", help="stop after Gemini specs")
    parser.add_argument("--no-push", action="store_true", help="skip git commit and push")
    args = parser.parse_args()

    _load_env_file()
    if "GEMINI_API_KEY" not in os.environ:
        sys.exit("Set GEMINI_API_KEY in .env (see .env.example).")

    _git("pull", "--ff-only")
    new_sites = _write_specs_for_new_urls()
    if not new_sites:
        print("No new URLs in urls.txt. Running the queue anyway.")
    if args.specs_only:
        return

    for prompt in CODEX_PROMPTS:
        _run(_codex_command(prompt))

    if not args.no_push:
        _commit_and_push(new_sites)
    print("\nDone. Review queue.md rows marked `built`, then run `npm run dev` in web/.")


def _write_specs_for_new_urls() -> list[str]:
    lines = URLS_PATH.read_text().splitlines()
    names = []
    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        url, _, note = (part.strip() for part in stripped.partition("|"))
        print(f"\n=== {url}")
        work_dir = WORK_DIR / _domain(url)
        try:
            recordings = record_site(url, work_dir)
            name = write_spec(recordings, url, note or None, work_dir / "gemini-answer.txt")
        except Exception as error:  # one bad site must not stop the batch
            print(f"!! skipped {url}: {error}")
            continue
        print(f"spec written: sites/{name}/spec.md")
        names.append(name)
        lines[index] = f"# done {date.today()} -> {name} | {stripped}"
        URLS_PATH.write_text("\n".join(lines) + "\n")
    return names


def _codex_command(prompt: str) -> list[str]:
    """Model and effort come from .env; unset means your ~/.codex/config.toml defaults."""
    command = ["codex", "exec", "--sandbox", "workspace-write",
               # network on: next/font downloads Google Fonts during `npm run build`
               "-c", "sandbox_workspace_write.network_access=true",
               "--cd", str(REPO_ROOT)]
    if model := os.environ.get("CODEX_MODEL"):
        command += ["--model", model]
    if effort := os.environ.get("CODEX_REASONING_EFFORT"):
        command += ["-c", f'model_reasoning_effort="{effort}"']
    return command + [prompt]


def _commit_and_push(new_sites: list[str]) -> None:
    _git("add", "-A")
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=REPO_ROOT).returncode == 0:
        print("Nothing to commit.")
        return
    message = f"Add {', '.join(new_sites)}" if new_sites else "Process site queue"
    _git("commit", "-m", message)
    _git("push", "origin", "main")


def _domain(url: str) -> str:
    return urlparse(url).netloc.removeprefix("www.").replace(".", "-") or "site"


def _load_env_file() -> None:
    env_path = REPO_ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text().splitlines():
        key, separator, value = line.partition("=")
        if separator and not key.strip().startswith("#") and value.strip():
            os.environ.setdefault(key.strip(), value.strip())


def _git(*arguments: str) -> None:
    _run(["git", *arguments])


def _run(command: list[str]) -> None:
    print("$", " ".join(command))
    subprocess.run(command, cwd=REPO_ROOT, check=True)


if __name__ == "__main__":
    main()
