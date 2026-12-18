#!/usr/bin/env python3
"""One-line Wi-Fi router confession comedy entry for make.fun."""

import os

ENTRY_LINE = (
    "I don't die at 11pm, I clock out \u2014 you streamed for 14 hours "
    "and called it working from home."
)


def main() -> None:
    print(ENTRY_LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
