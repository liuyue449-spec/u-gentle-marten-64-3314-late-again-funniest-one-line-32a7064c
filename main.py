#!/usr/bin/env python3
"""Write this entry's one-line excuse to /output/entry.txt."""

import os

ENTRY_LINE = "Sorry I'm late — the lift stopped at every floor to let out people who weren't there, and I was too polite to leave."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
