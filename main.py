#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's
life choices, in the cat's own voice — to /output/entry.txt.
Python 3, standard library only; deterministic output.
"""

import hashlib
import os

ENTRY = (
    "Human, you traded nine lives of naps for a glowing rectangle "
    "and call it a career. I sleep sixteen hours a day and still "
    "outrank you."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"Entry must be 1-199 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH} (sha256 {digest})")


if __name__ == "__main__":
    main()
