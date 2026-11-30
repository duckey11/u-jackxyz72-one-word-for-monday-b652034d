#!/usr/bin/env python3
"""One Word for Monday: write the chosen replacement name to entry.txt.

The word is "Zora": a genuine first name, tied to the first light of
the day, which is exactly the feeling a week should open with. It is
brief, clear to pronounce, and sticks after a single hearing. It
behaves like a name on a calendar, not a label for a mood, and it
drops cleanly into everyday sentences where Monday used to sit
("See you on Zora", "Zora morning").

Deterministic: the same word is written on every run.
Standard library only. No network, no input files.
"""

import os
import sys

WORD = "Zora"


def output_dir():
    # Honour an explicit output directory when one is supplied, so the
    # program also works in a grading sandbox that redirects output.
    for arg in sys.argv[1:]:
        if arg.startswith("--output-dir="):
            return arg.split("=", 1)[1]
    return os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
