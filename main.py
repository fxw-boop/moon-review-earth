#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth
after watching it for four billion years, to /output/entry.txt.
One line only, English, at most 140 characters.
"""

import os

LINE = (
    "Four billion years of pulling your tides, and all Earth has learned "
    "is to stare back through telescopes and call it science."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
