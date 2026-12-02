#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Deterministic entrypoint: writes a single horoscope line to
/output/entry.txt. No network, no third-party dependencies.
"""
import os

HOROSCOPE = (
    "Mercury retrograde will reopen your old pull request, "
    "and the reviewer who closed it will remember your name."
)
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
