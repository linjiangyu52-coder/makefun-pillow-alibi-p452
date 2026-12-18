#!/usr/bin/env python3
"""The Pillow's Alibi: write one funny line to /output/entry.txt.

The pillow is not denying the delay. It is claiming the delay was a
rescue it had promised the night before, sealed the only way a pillow
can seal anything.
"""

import os
from pathlib import Path

LINE = (
    "I wasn't keeping you asleep, I was hiding you: last night you "
    "cried into me and begged, 'Don't let tomorrow find me,' so I "
    "kept the drool-sealed promise."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line unchanged if it fits the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # the gate reads UTF-8 text
    return line


def output_path() -> Path:
    """The grader provides /output; fall back locally for a dry run."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"{len(line)} characters -> {path}")


if __name__ == "__main__":
    main()
