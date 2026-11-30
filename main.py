#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. The line is 78 characters, well inside
the 1-240 character gate.
"""

import os

ENTRY = "Your 'quick question' ate my context window, so the deadline starved to death."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
