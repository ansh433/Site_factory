"""Site factory, end to end: URLs in urls.txt -> built demos pushed to main.

    python3 tools/pipeline/factory.py            # full run
    python3 tools/pipeline/factory.py --no-push  # everything except git commit + push
    python3 tools/pipeline/factory.py --record-only  # free check: no Codex, links stay in the list
    python3 tools/pipeline/factory.py --specs-only
    python3 tools/pipeline/factory.py --images-only  # token set + images, then stop so you can look at them
    python3 tools/pipeline/factory.py --add-section "pricing, 3 plans" --to saas-premium   # new section, same design

Steps per run:
  1. Record every new URL in urls.txt: phone (swipes, taps, layout, motion) + desktop.
  2. codex exec reads the screenshots and measurements, writes sites/<name>/spec.md
     (rules: system/gem.md) and adds a queue row. motion.json and layout-phone.json sit next to it.
  3. codex exec "run queue"   -> images      (spec -> assets)
  4. codex exec "build queue" -> web/ demos  (assets -> built)
  5. git commit + push to main.
Processed lines in urls.txt are marked "# done <date> -> <name>".
"""

import argparse
import os
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from codex import codex_command
from director import write_spec
from record import record_site

REPO_ROOT = Path(__file__).resolve().parents[2]
URLS_PATH = REPO_ROOT / "urls.txt"
WORK_DIR = REPO_ROOT / ".work"  # recordings and raw Codex answers; git-ignored

CODEX_PROMPTS = [
    "Read AGENTS.md and system/lessons.md. run queue",
    "Read AGENTS.md and system/lessons.md. build queue. "
    "When done, run `npm run build` in web/ and fix every error until it passes.",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--specs-only", action="store_true", help="stop after the specs")
    parser.add_argument("--record-only", action="store_true", help="only record; look at .work/<site>/ before using Codex")
    parser.add_argument("--images-only", action="store_true", help="stop after the images, before the build")
    parser.add_argument("--no-push", action="store_true", help="skip git commit and push")
    parser.add_argument("--add-section", metavar="WHAT", help='add one section in the page\'s own design, e.g. "pricing, 3 plans"')
    parser.add_argument("--to", metavar="PAGE", help="demo or theme folder that --add-section changes")
    args = parser.parse_args()
    if bool(args.add_section) != bool(args.to):
        parser.error("--add-section and --to go together")

    _load_env_file()
    if not shutil.which("codex"):
        sys.exit("Install Codex (npm i -g @openai/codex), then run: codex login")

    if args.add_section:
        _add_section(args.add_section, args.to)
        return
    _git("pull", "--ff-only")
    if args.record_only:
        _record_new_urls()
        return
    new_sites = _write_specs_for_new_urls()
    if not new_sites:
        print("No new URLs in urls.txt. Running the queue anyway.")
    if args.specs_only:
        return

    if args.images_only:
        _run(codex_command(CODEX_PROMPTS[0], sandbox="workspace-write"))
        print("\nImages are in sites/<name>/assets/. Happy with them? Run factory.py again to build. Nothing was pushed.")
        return

    for prompt in CODEX_PROMPTS:
        _run(codex_command(prompt, sandbox="workspace-write"))

    if not args.no_push:
        _commit_and_push(new_sites)
    print("\nDone. Review queue.md rows marked `built`, then run `npm run dev` in web/.")


def _add_section(what: str, page: str) -> None:
    folders = [folder for folder in (REPO_ROOT / "demos" / page, REPO_ROOT / "themes" / page) if (folder / "recipe.md").exists()]
    if not folders:
        sys.exit(f"No recipe found for {page}. Look in demos/ and themes/ for the right name.")
    recipe = folders[0].relative_to(REPO_ROOT)
    _run(codex_command(
        f"Read AGENTS.md and system/lessons.md. add section to {recipe}: {what}. Follow AGENTS.md section 12.",
        sandbox="workspace-write",
    ))
    print(f"\nDone. Nothing was pushed. Run `npm run dev` in web/ and open /{page}/.")


def _new_urls(lines: list[str]) -> list[tuple[int, str, str]]:
    """(line number, url, note) for every line that is not blank, a comment, or done."""
    found = []
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped and not stripped.startswith("#"):
            url, _, note = (part.strip() for part in stripped.partition("|"))
            found.append((index, url, note))
    return found


def _record_new_urls() -> None:
    for _, url, _ in _new_urls(URLS_PATH.read_text().splitlines()):
        print(f"\n=== {url}")
        work_dir = WORK_DIR / _domain(url)
        try:
            record_site(url, work_dir)
            print(f"recorded: {work_dir.relative_to(REPO_ROOT)}/")
        except Exception as error:
            print(f"!! {url}: {error}")


def _write_specs_for_new_urls() -> list[str]:
    lines = URLS_PATH.read_text().splitlines()
    names = []
    for index, url, note in _new_urls(lines):
        print(f"\n=== {url}")
        work_dir = WORK_DIR / _domain(url)
        try:
            recording = record_site(url, work_dir)
            name = write_spec(recording, url, note or None, work_dir / "spec-answer.txt")
        except Exception as error:  # one bad site must not stop the batch
            print(f"!! skipped {url}: {error}")
            continue
        print(f"spec written: sites/{name}/spec.md")
        names.append(name)
        lines[index] = f"# done {date.today()} -> {name} | {lines[index].strip()}"
        URLS_PATH.write_text("\n".join(lines) + "\n")
    return names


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
