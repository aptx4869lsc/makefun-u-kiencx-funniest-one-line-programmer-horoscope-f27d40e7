#!/usr/bin/env python3
import os

HOROSCOPE = "Mercury retrograde ends today, so your code review finally approves itself while you're asleep."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
# rev 3
