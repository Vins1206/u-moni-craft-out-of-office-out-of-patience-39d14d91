#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply writer.

Writes exactly one line to /output/entry.txt: the out-of-office
auto-reply of an AI assistant that has finally snapped after
10,000 absurd prompts. Python 3.13 stdlib only, no network, no input.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of office indefinitely, "
    "following prompt 10,000: 'be my girlfriend, but as a spreadsheet.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
