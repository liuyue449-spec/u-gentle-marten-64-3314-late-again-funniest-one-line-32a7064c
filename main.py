#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Emits one hand-written, single-line excuse for being late to work
into <output dir>/entry.txt. The output directory is /output by
default and MAKEFUN_OUTPUT_DIR when set (local runs use an isolated
directory so parallel entries never overwrite each other).

Gate the entry must satisfy: UTF-8 text, 1 to 159 characters,
a single line, not only white space.
"""

import os
import sys

# One line, 116 characters. A straight-faced excuse with a premise
# the rest of the field is unlikely to use: no alarm, no traffic,
# no dog -- a lift that stops for passengers who are not there,
# and a narrator too polite to walk away from it.
LINE = (
    "Sorry I'm late \u2014 the lift stopped at every floor "
    "to let out people who weren't there, and I was too "
    "polite to leave."
)


def checked(text):
    """Return the entry or raise if it breaks the gate."""
    if not text or text.strip() != text:
        raise ValueError("entry must not be empty or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 159:
        raise ValueError(f"entry is {len(text)} chars, over the 159 cap")
    return text


def main():
    try:
        entry = checked(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
