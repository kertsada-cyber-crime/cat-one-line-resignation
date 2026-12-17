#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes a single line — a house cat's formal resignation from its job of
living with its human — to /output/entry.txt (or ./output/entry.txt when
run locally without /output).

Stdlib only. Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "I hereby resign, effective today: the dawn yowling was unpaid "
    "overtime, the litter box was never in my contract, and the "
    "neighbours pay in salmon."
)


def main() -> None:
    # Gate: 1-200 chars, one line, at most 25 words.
    assert 1 <= len(LINE) <= 200, "entry out of gate"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.split()) <= 25, "entry over 25 words"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
