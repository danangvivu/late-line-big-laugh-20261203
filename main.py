#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short late-for-work excuse to /output/entry.txt.
The line is a single excuse, 1-140 characters, UTF-8.
"""

import os

LINE = (
    "I left at 7:15. The lift died on floor 12 with Mrs Alvarez from HR "
    "\u2014 we bonded for 40 minutes, and she still docked me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
