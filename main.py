#!/usr/bin/env python3
"""Last Cookie Excuse: one line, at most 120 characters.

Excuse first, as the brief asks: the cookie itself gave a written
instruction in icing, and the holidays are no time to argue with
written instructions.
"""
import os
from pathlib import Path

MAX_CHARS = 120


def excuse() -> str:
    return (
        "The last cookie said 'eat me' in icing, and I don't argue with "
        "written instructions during the holidays."
    )


def validate(line: str) -> None:
    assert line == line.strip(), "no leading/trailing space"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars over cap"
    assert "  " not in line, "single spaces only"


def main() -> None:
    line = excuse()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
