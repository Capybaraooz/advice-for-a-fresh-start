"""Write one line of advice for someone starting over.

The line keeps a fresh start at a human scale: three small, concrete
actions for today, with permission for tomorrow to be bigger.
"""

import os

LINE = "Start at the size of today: clear one surface, send one honest message, take one walk — tomorrow can be bigger."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
