#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt for make.fun bounty
u-bryanphan-restart-required-to-update-the-honest-one-38780de7.
Python 3.13, stdlib only.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the report "
    "due in an hour, and the best sentence you have written all year will "
    "vanish in 60 seconds. We never asked, either."
)


def validate(line: str) -> str:
    """Gate check: entry must be 1-199 chars, non-blank, exactly one line."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry is blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if not 1 <= len(stripped) <= 199:
        raise ValueError(f"entry is {len(stripped)} chars, must be 1-199")
    return stripped


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
