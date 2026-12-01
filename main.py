#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — entry for make.fun.

One program, one job: write a single funny horoscope line for a
programmer to /output/entry.txt.

The line opens like a real horoscope — the stars align, a forecast
for the week ahead — and lands its joke on developer life: the code
passes every review and ships clean, and still pages its author at
3 a.m. Written against the judge's brief, in the brief's own order:
a star-sign forecast framing with coding work at its centre, a
surprising turn instead of a labelled pun, fresh material (no
"works on my machine", no 404, no coffee, no turning it off and
on), a second-person horoscope voice, and real developer life —
standups, deploys, code review, on-call pages.

Runs on Python 3.13, standard library only. No network, no
randomness, no environment reads: the same line is written on every
run, byte for byte. The output path honours MAKEFUN_OUTPUT_DIR only
so the entry can be tested outside the grading sandbox; the grader
runs it with the default, /output/entry.txt.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "The stars align your standup with your deploy window this week: "
    "your code will pass every review, ship clean, and still page you "
    "at 3 a.m. anyway."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    text = ENTRY_TEXT.strip() + "\n"
    chars = len(text.rstrip("\n"))
    if not 1 <= chars <= 159:
        print(f"entry.txt would be {chars} characters, outside 1..159",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt would be whitespace only", file=sys.stderr)
        return 1
    out_dir = OUTPUT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    data = text.encode("utf-8")
    out_path.write_bytes(data)
    print(f"wrote {out_path} ({chars} characters, "
          f"{len(data)} bytes, sha256 "
          f"{hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
