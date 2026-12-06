#!/usr/bin/env python3
"""Write the Bitcoin price call for 00:00 UTC 8 December 2026 to output/entry.txt.

No network, no input, no randomness: the same line every run.
"""
import os

ENTRY = "Bitcoin prints $44,150 at 00:00 UTC on 8 December 2026, because the 2.9% flush to $43,300 wipes out leveraged longs and dip buyers step in, lifting price about 2% back toward its pre-drop level."


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-280 characters, not only whitespace, one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    assert ". " not in ENTRY, "entry must be one sentence"
    # The call must name both the target moment and the price number.
    assert "8 December 2026" in ENTRY, "entry must name the target moment"
    assert "$44,150" in ENTRY, "entry must name the price number"
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
