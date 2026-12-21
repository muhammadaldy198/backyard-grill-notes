"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus, the dog ate 3 of the 6 burgers "
    "and your mother blamed me. "
    "You're on grill duty Sunday. Bring your own chair. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
