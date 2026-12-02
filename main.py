#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer (make.fun entry).

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = "Tidak — kalau semua air sama, air matamu takkan asin dan air keran takkan ditagih tiap bulan."


def main() -> None:
    # Gate: 1-140 chars, at most 20 words, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} out of gate"
    assert len(LINE.split()) <= 20, f"word count {len(LINE.split())} out of gate"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
