#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
watching it for four billion years, to /output/entry.txt.
"""

import os

LINE = (
    "Four billion years of pulling your tides, and the first thing "
    "you do when you finally look back is call me lonely."
)


def main() -> None:
    # Gate (from competition.yaml): /output/entry.txt must be UTF-8 text
    # of 1-140 characters, not only whitespace, one line, one sentence.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "exactly one sentence"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
