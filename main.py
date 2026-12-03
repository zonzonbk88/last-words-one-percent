#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen goes
black to /output/entry.txt. Gate: UTF-8 text, 1-200 characters, not only
whitespace.
"""

import os

LINE = "I lied about the 20 percent. There was never a 20 percent."


def verify_entry(text: str) -> None:
    """Check the entry against the bounty gate: UTF-8 text, 1-200
    characters, not only whitespace. Raises ValueError on any failure.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    if not text.strip() or text.isspace():
        raise ValueError("entry must not be blank or whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc


def main() -> None:
    line = LINE.strip()
    verify_entry(line)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    verify_entry(written.strip())
    if written != line + "\n":
        raise ValueError("read-back does not match the entry line")


if __name__ == "__main__":
    main()
