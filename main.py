#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy -- make.fun entry.

Writes a one-line hotel review, in the voice of a very unimpressed
cat guest, to /output/entry.txt. The review must be a single line of
1-159 characters with no trailing newline.
"""

import os

ENTRY = (
    "Bed: warm, but staff keeps sleeping in it. "
    "Kitchen: same brown pebbles, from a chef who never tasted his cooking. "
    "Housekeeping sat on me twice. Two stars."
)

MIN_LEN = 1
MAX_LEN = 159
OUTPUT_PATH = "/output/entry.txt"


def main():
    if not MIN_LEN <= len(ENTRY) <= MAX_LEN:
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, must be {MIN_LEN}-{MAX_LEN}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    try:
        ENTRY.encode("ascii")
    except UnicodeEncodeError:
        raise SystemExit("entry must be plain ASCII text")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: file does not match entry")
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
