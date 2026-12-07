"""Small helper for organising weekly course assignments.

Usage:
    python -m assignments new 2 "Shell scripting"   # create weeks/week02-shell-scripting/
    python -m assignments index                     # rebuild the table in README.md
    python -m assignments list                      # print weeks and their files
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
WEEKS_DIR = REPO_ROOT / "weeks"
README = REPO_ROOT / "README.md"

INDEX_START = "<!-- WEEK-INDEX:START -->"
INDEX_END = "<!-- WEEK-INDEX:END -->"
WEEK_PATTERN = re.compile(r"^week(\d{2})-(.+)$")

WEEK_README_TEMPLATE = """# Week {num}: {title}

## Topics covered
-

## Exercises
| Exercise | Folder | Status |
|---|---|---|
| 1 | | |

## Commands used
```bash

```

## Notes
"""


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def week_folders(weeks_dir: Path = WEEKS_DIR) -> list[Path]:
    if not weeks_dir.exists():
        return []
    return sorted(p for p in weeks_dir.iterdir() if p.is_dir() and WEEK_PATTERN.match(p.name))


def week_title(folder: Path) -> str:
    """Read the title from the week's README heading, else derive it from the folder name."""
    readme = folder / "README.md"
    if readme.exists():
        first = readme.read_text(encoding="utf-8").splitlines()[:1]
        if first and first[0].startswith("# "):
            return first[0][2:].split(":", 1)[-1].strip()
    return WEEK_PATTERN.match(folder.name).group(2).replace("-", " ").title()


def create_week(number: int, title: str, weeks_dir: Path = WEEKS_DIR) -> Path:
    folder = weeks_dir / f"week{number:02d}-{slugify(title)}"
    existing = [p for p in week_folders(weeks_dir) if p.name.startswith(f"week{number:02d}-")]
    if existing:
        raise FileExistsError(f"Week {number} already exists: {existing[0].name}")
    folder.mkdir(parents=True)
    (folder / "README.md").write_text(
        WEEK_README_TEMPLATE.format(num=number, title=title), encoding="utf-8"
    )
    return folder


def build_index(weeks_dir: Path = WEEKS_DIR) -> str:
    rows = ["| Week | Topic | Folder |", "|---|---|---|"]
    for folder in week_folders(weeks_dir):
        num = int(WEEK_PATTERN.match(folder.name).group(1))
        rel = folder.relative_to(weeks_dir.parent).as_posix()
        rows.append(f"| {num} | {week_title(folder)} | [{folder.name}]({rel}/) |")
    return "\n".join(rows)


def update_readme(readme: Path = README, weeks_dir: Path = WEEKS_DIR) -> None:
    text = readme.read_text(encoding="utf-8")
    if INDEX_START not in text or INDEX_END not in text:
        raise ValueError(f"README is missing the {INDEX_START} / {INDEX_END} markers")
    before, rest = text.split(INDEX_START, 1)
    _, after = rest.split(INDEX_END, 1)
    new_block = f"{INDEX_START}\n{build_index(weeks_dir)}\n{INDEX_END}"
    readme.write_text(before + new_block + after, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="assignments", description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="create a folder for a new week")
    new.add_argument("week", type=int)
    new.add_argument("title")

    sub.add_parser("index", help="rebuild the week table in README.md")
    sub.add_parser("list", help="list weeks and their files")

    args = parser.parse_args(argv)

    if args.command == "new":
        folder = create_week(args.week, args.title)
        update_readme()
        print(f"Created {folder.relative_to(REPO_ROOT)}")
    elif args.command == "index":
        update_readme()
        print("README.md index updated")
    elif args.command == "list":
        for folder in week_folders():
            print(folder.name)
            for f in sorted(folder.rglob("*")):
                if f.is_file():
                    print(f"    {f.relative_to(folder)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
