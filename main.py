"""Write one funny excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: my toddler hid both my shoes, then charged me "
    "one biscuit to reveal only the left one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
