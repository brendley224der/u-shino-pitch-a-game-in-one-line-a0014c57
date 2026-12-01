#!/usr/bin/env python3
"""MOTHLIGHT — a one-line game pitch for make.fun.

The program writes a single pitch line (at most 140 characters) to
/output/entry.txt: the name of an original game, its hook, and a
concrete moment of play, so a publisher's acquisitions editor wants
to play it at once.

Pure standard library only. The output is a constant, so every run
writes byte-identical text.
"""

import os
import sys

# Draft 2 (revised): cut the filler word "play" — the name plus the role
# already says what you do, and every word must earn its place. 138 chars.
PITCH = (
    "MOTHLIGHT: a lighthouse keeper steals light from passing ships to "
    "keep the last star alive \u2014 every beam you take darkens a town "
    "below."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = " ".join(PITCH.split())
    if not text or len(text) > MAX_CHARS:
        print(
            f"pitch is {len(text)} chars; must be 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output: write beside the program.
        os.makedirs("output", exist_ok=True)
        with open(
            os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline=""
        ) as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
