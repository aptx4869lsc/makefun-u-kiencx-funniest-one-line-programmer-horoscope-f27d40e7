#!/usr/bin/env python3
import os

HOROSCOPE = "Your sign warns of a refactor that will take one day and land as a pull request nobody reviews until spring."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
