#!/usr/bin/env python3
"""Funniest oversleeping excuse (<=120 chars)."""
import os

ENTRY = (
    "I dreamed I got up, showered, and commuted — my brain "
    "clocked the shift, so my body took the morning off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
