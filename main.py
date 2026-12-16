"""One-Liner Laughs entry: writes a single funny one-liner to /output/entry.txt."""

import os

LINE = "Sorry I missed your call — I watched it ring like a nature documentary, and you never interfere."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
