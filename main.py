#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

A make.fun free one-liner bounty entry: one funny line, max 280
characters, in the cat's own voice. The cat is not sorry.
"""

import os

LINE = (
    "I didn't knock it over. I promoted it to the floor, where it can "
    "finally live up to its potential: a barefoot trap at 3 a.m."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1..280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)}/280 characters)")


if __name__ == "__main__":
    main()
