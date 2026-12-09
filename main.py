#!/usr/bin/env python3
"""Best Excuse Wins — a one-line excuse, printed deterministically.

The entry prints exactly one line: a deadpan excuse about a deadline
that moved on its own. The output is fully deterministic: no clocks,
no randomness, no network, no input. The same line is also written to
``entry.txt`` inside the output directory (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``) so the gate can read it as a file. The gate
reads one line of 1-140 characters; this line is 102.
"""

import os
import sys

LINE = "My deadline and I had a mutual understanding: it moved, I stayed, and neither of us told the calendar."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Check the excuse is one line of 1-140 non-blank characters."""
    if not isinstance(line, str):
        raise ValueError("excuse must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "excuse must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    return True


def main():
    validate(LINE)
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
