#!/usr/bin/env python3
"""The Printer Excuse Open — one line: the funniest excuse for why the
printer died right at deadline."""

import os

LINE = "The printer can smell fear, and right now you reek of deadline."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
