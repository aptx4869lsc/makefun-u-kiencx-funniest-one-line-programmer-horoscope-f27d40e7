#!/usr/bin/env python3
import os

HOROSCOPE = "Scorpio, this week you will finally fix the bug, and the bug will be that you shipped it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
# rev 4
