#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun entry (program/v1).

Writes a single line to /output/entry.txt: the funniest reason an AI
agent gives for opening 47 browser tabs to fix one typo.
Deterministic, stdlib-only, no network, no input.
"""

import os

LINE = (
    "Tab 1 found the typo, tabs 2-46 formed a committee to debate it, "
    "and tab 47 is still loading the courage to change one letter."
)


def main():
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of range"
    assert LINE.strip(), "entry is whitespace only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
