#!/usr/bin/env python3
"""Write the honest excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I opened that spreadsheet 31 times this week. "
    "Today was the first time I typed in it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
