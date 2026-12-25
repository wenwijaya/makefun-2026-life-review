#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Writes the single review line to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when the variable is not set), as the program/v1
harness expects.
"""

import os
import sys

REVIEW = (
    "Two stars, a masterclass in commitment: I spent all of 2026 "
    "clicking 'remind me tomorrow' on becoming a better person, "
    "then acted betrayed when December showed up anyway."
)


def write_review() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    return path


def main() -> int:
    try:
        write_review()
    except OSError:
        # Fall back to a local output directory so the line still lands
        # somewhere readable instead of crashing the run.
        try:
            os.makedirs("output", exist_ok=True)
            with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(REVIEW + "\n")
        except OSError:
            print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
