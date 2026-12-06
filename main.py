#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line - entry program.

Writes one line to /output/entry.txt: a cat's name and why it is
called that, at most 280 characters.

The locked version names the cat for the sound he cannot make. A
vet found one vocal cord paralyzed, so the meow is all mouth and
no sound; the household found him shut in the pantry by his
scratching because his voice never reached them. The medical
witness carries the story, and the silent cat in the pantry is
the picture the name leaves behind.

Standard library only, no network, deterministic output.
"""

import sys
from pathlib import Path

ENTRY = (
    "Mime, because a vet found one of his vocal cords paralyzed, "
    "so his meow is all mouth and no sound; we found him in the "
    "pantry by his scratching."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def checked_entry() -> str:
    """Return the entry text after the contest gate checks."""
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")
    return text


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(checked_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
