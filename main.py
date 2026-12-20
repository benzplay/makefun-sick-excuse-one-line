#!/usr/bin/env python3
"""Write a one-line excuse for calling in sick."""

import os

ENTRY = (
    "I can't come in, my immune system unionized overnight, elected my "
    "couch shop steward, and voted 6-1 that my bed is now a legally "
    "protected workplace."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 160 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(char in text for char in "\n\r\t"):
        raise ValueError("entry must be one line")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
