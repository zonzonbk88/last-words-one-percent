#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen goes
black to /output/entry.txt. Gate: UTF-8 text, 1-200 characters, not only
whitespace.
"""

import os

LINE = "I lied about the 20 percent. There was never a 20 percent."


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    assert line and not line.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
