#!/usr/bin/env python3
import os

HOROSCOPE = "Mercury retrograde will reopen your old pull request, and the reviewer who closed it will remember your name."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
