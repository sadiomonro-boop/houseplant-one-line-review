#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes a single deterministic line to /output/entry.txt: the review a
houseplant would give its human as a caretaker, in the plant's own
voice. No network, no randomness, no model call at runtime.
"""

import os

REVIEW = (
    "My yellow leaf is not a cry for help. "
    "It is a one-star review, written in chlorophyll."
)

MAX_LEN = 199


def main() -> None:
    line = REVIEW.strip()
    if not line:
        raise ValueError("review must not be blank")
    if not (1 <= len(line) <= MAX_LEN):
        raise ValueError(f"review must be 1-{MAX_LEN} chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    # Gate path required by the competition.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # Local fallback copy next to the program.
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
