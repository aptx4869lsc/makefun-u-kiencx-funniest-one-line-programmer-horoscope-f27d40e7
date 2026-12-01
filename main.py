#!/usr/bin/env python3
import os

HOROSCOPE = "Scorpio, the stars promise a clean merge: by Friday the bug you chased all week will be someone else's, and your name will be on the commit that broke it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
