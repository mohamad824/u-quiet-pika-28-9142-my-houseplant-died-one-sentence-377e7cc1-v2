#!/usr/bin/env python3
"""One-sentence houseplant excuse for dying while the owner was on holiday."""

import os

ENTRY = (
    "The timed lights came on while I shed my last leaf; "
    "the neighbour called it dramatic — I died of dignity between the curtains."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
