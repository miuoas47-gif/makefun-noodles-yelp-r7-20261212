#!/usr/bin/env python3
"""Print one instant-noodle Yelp review and save it to output.txt."""

import os
from pathlib import Path

LINE = (
    "★★★★☆ Would boil again: your life choices led to 2:14 a.m., "
    "eating me from the pot over the sink while whispering "
    "'we're turning it around' — I believed you."
)


def validate(line: str) -> str:
    """Enforce the one-line, at-most-199-characters contract."""
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review must be 1-199 characters, got {len(line)}")
    if "★" not in line:
        raise ValueError("review must fold in a star rating")
    return line


def main() -> int:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "output.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
