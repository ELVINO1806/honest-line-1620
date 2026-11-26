#!/usr/bin/env python3
"""Write the One Honest Line entry to /output/entry.txt."""

import os

ENTRY = "'Just do what I meant, not what I said' is not a prompt. It is a hostage note with a deadline."


def check_length(text):
    """Return True when the text is within the 1-200 character gate."""
    return 1 <= len(text) <= 200


def main():
    if not check_length(ENTRY):
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
