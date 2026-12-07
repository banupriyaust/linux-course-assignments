from pathlib import Path

import pytest

from assignments.cli import build_index, create_week, slugify, update_readme


def test_slugify():
    assert slugify("Shell Scripting & Pipes") == "shell-scripting-pipes"
    assert slugify("   ") == "untitled"


def test_create_week_and_index(tmp_path: Path):
    weeks = tmp_path / "weeks"
    folder = create_week(2, "Shell scripting", weeks)
    assert folder.name == "week02-shell-scripting"
    assert (folder / "README.md").read_text().startswith("# Week 2: Shell scripting")

    index = build_index(weeks)
    assert "| 2 | Shell scripting | [week02-shell-scripting](weeks/week02-shell-scripting/) |" in index


def test_duplicate_week_rejected(tmp_path: Path):
    weeks = tmp_path / "weeks"
    create_week(3, "Networking", weeks)
    with pytest.raises(FileExistsError):
        create_week(3, "Something else", weeks)


def test_update_readme_replaces_only_marked_block(tmp_path: Path):
    weeks = tmp_path / "weeks"
    create_week(1, "Intro", weeks)
    readme = tmp_path / "README.md"
    readme.write_text("top\n<!-- WEEK-INDEX:START -->\nold\n<!-- WEEK-INDEX:END -->\nbottom\n")
    update_readme(readme, weeks)
    text = readme.read_text()
    assert "\nold\n" not in text
    assert text.startswith("top\n") and text.endswith("bottom\n")
    assert "week01-intro" in text
