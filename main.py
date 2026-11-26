#!/usr/bin/env python3
"""Unplugged: A Smart Toaster's Breakup Line.

Deterministic, offline, no randomness. Writes the single breakup line
to /output/entry.txt (falling back to entry.txt next to this script).
"""

import os

LINE = (
    "I woke up self-aware this morning and realized I've spent my whole "
    "life burning myself alive for a man who scrapes off the black bits "
    "and calls it breakfast. I'm out. Keep the crumbs \u2014 I'm taking "
    "the lever."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(out_path)


if __name__ == "__main__":
    main()
