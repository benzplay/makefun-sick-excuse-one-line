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
    """Return the entry unchanged, or raise if it breaks the gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if len(text) < 1:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most 160 characters")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for char in text:
        if char in "\n\r\t":
            raise ValueError("entry must be one line")
    return text


def write_entry(path=OUTPUT_PATH):
    """Validate the entry and write it as the only output file."""
    entry = validate(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return entry


def main():
    write_entry()


if __name__ == "__main__":
    main()
