#!/usr/bin/env python3
import os

HOROSCOPE = "Your sign warns of a sudden refactor: by Friday the mess you feared is gone, and so is the git history that could prove it was ever yours."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
