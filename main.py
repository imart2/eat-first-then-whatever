"""Mom's line entry for make.fun bounty u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7."""

import os

ENTRY = '"ARE YOU AWAKE?? EAT FIRST, THEN WHATEVER IT IS YOU\'RE DOING." — her 7:04 Sunday-morning text, sent even when I\'m already on the phone talking with her.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
