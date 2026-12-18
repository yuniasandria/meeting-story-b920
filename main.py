#!/usr/bin/env python3
"""Funniest excuse for missing a meeting: one sentence, at most 20 words.

Writes the line to $ENTRY_OUT/entry.txt (default /output/entry.txt).
Standard library only, deterministic, no network or randomness.
"""
import os
import sys

LINE = (
    "Sorry, I remembered the meeting perfectly, just one hour after "
    "it became a story about me."
)


def main():
    words = LINE.split()
    if not 1 <= len(words) <= 20:
        print("entry must be 1-20 words, got %d" % len(words), file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith(".") or "\n" in LINE:
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
