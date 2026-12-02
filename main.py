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
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOROSCOPE + "\n")


if __name__ == "__main__":
    main()
# rev 4
