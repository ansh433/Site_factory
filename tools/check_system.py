#!/usr/bin/env python3
"""Find anything in a section that bypasses the design system.

    python3 tools/check_system.py pricing-orion-01-01     # one or more section ids
    python3 tools/check_system.py --all                   # overview of the whole library
"""
import re
import sys
from pathlib import Path

SECTIONS_DIR = Path(__file__).resolve().parents[1] / "web/src/sections"

PALETTE = "slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose"
RULES = [
    ("hard-coded colour", re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![\w-])|\b(?:rgb|hsl|oklch)a?\([\d.]"), "use a token colour: bg-surface, text-muted, bg-accent"),
    ("Tailwind palette colour", re.compile(rf"\b(?:bg|text|border|fill|stroke|from|via|to|ring)-(?:{PALETTE})-\d{{2,3}}\b"), "use a token colour"),
    ("one-off text size", re.compile(r"\btext-(?:\[(?:clamp|[\d.]+(?:px|rem|em))[^\]]*\]|xs|sm|base|lg|[2-9]?xl)(?![\w-])"), "use a text style: t-h2, t-body, t-label"),
    ("one-off letter spacing", re.compile(r"\btracking-[\w\[]\S*"), "it belongs to the text style"),
    ("one-off line height", re.compile(r"\bleading-[\w\[][^\s\"'`]*"), "it belongs to the text style"),
    ("one-off corner radius", re.compile(r"\brounded-(?:\[[^\]]+\]|sm|md|lg|[2-4]?xl)(?![\w-])"), "use Card, or rounded-tk-sm / -md / -lg"),
    ("one-off shadow", re.compile(r"\bshadow-(?:\[[^\]]+\]|sm|md|lg|[2]?xl)(?![\w-])"), "use shadow-card or shadow-lift"),
]


def problems_in(path: Path) -> list[str]:
    found = []
    for number, line in enumerate(path.read_text().splitlines(), start=1):
        for name, pattern, fix in RULES:
            found += [f"  line {number}: {name} `{match.group()}` → {fix}" for match in pattern.finditer(line)]
    return found


def main() -> None:
    names = sys.argv[1:]
    if not names:
        sys.exit(__doc__)
    show_all = names == ["--all"]
    paths = sorted(SECTIONS_DIR.glob("*.tsx")) if show_all else [SECTIONS_DIR / f"{name}.tsx" for name in names]
    total = 0
    for path in paths:
        if not path.exists():
            sys.exit(f"No such section: {path.stem}")
        problems = problems_in(path)
        total += len(problems)
        print(f"{path.stem}: {len(problems)} problem(s)" if problems else f"{path.stem}: follows the system")
        if not show_all:
            print("\n".join(problems))
    sys.exit(1 if total and not show_all else 0)


if __name__ == "__main__":
    main()
