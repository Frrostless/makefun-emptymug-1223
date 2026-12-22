#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

This small program carries a single text message from an empty
desk mug to its owner at 3 PM, begging for an afternoon refill.
The whole entry is the one line stored in the LINE constant
below: the mug presents its evidence (empty since 9:40, 4,000
words typed, the water bottle refilled twice) and closes with
the obvious instruction.

When executed, the program validates that the line really is a
single line of at most 160 characters, writes it to entry.txt
inside the output directory named by the MAKEFUN_OUTPUT_DIR
environment variable (falling back to /output), and prints it
to stdout so a human running it locally can see the result
immediately.
Version 1 keeps the evidence-and-handle text.
"""

import os
import sys
from pathlib import Path


LINE = "It's 3 PM. I've been empty since 9:40, you've typed 4,000 words, and the water bottle got refilled twice. I have a handle. Use it."


def validate(text: str) -> str:
    """Return text unchanged if it is a valid mug text.

    A valid entry is exactly one line (no newline characters)
    whose length is between 1 and 160 characters inclusive.
    Anything else raises ValueError with a short explanation.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1..160 characters")
    return text


def output_path() -> Path:
    """Resolve where entry.txt should be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    """Validate LINE, persist it, and echo it to stdout."""
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
