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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOROSCOPE + "\n")


if __name__ == "__main__":
    main()
