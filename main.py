#!/usr/bin/env python3
"""Entry for make.fun: 'One Line: The Funniest Excuse for Being Late to Work'.

Writes one original single-sentence English excuse (at most 160
characters) as UTF-8 text to /output/entry.txt, then reads it back
and verifies the exact bytes. No network; deterministic.
"""

import os

EXCUSE = (
    "I left on time, but my houseplants staged a work-life-balance "
    "intervention—complete with charts—and honestly, they made some "
    "excellent points."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert EXCUSE.strip(), "excuse must not be blank"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert 1 <= len(EXCUSE) <= 160, f"excuse must be 1-160 chars, got {len(EXCUSE)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE, "read-back mismatch"
    assert 1 <= len(written) <= 500, "gate requires 1-500 characters"
    print(f"Wrote {len(EXCUSE)} characters (limit 160) to {OUTPUT_PATH}")
    print(EXCUSE)


if __name__ == "__main__":
    main()
