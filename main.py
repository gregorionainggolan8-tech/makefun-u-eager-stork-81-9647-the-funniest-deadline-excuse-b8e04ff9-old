#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun program/v1 entry.

Writes one original one-line excuse to /output/entry.txt.
Pure standard library: no network, no model calls, no input.
The line is fixed in this file, so every run is byte-identical.
"""

import os

TARGET = "/output/entry.txt"
LIMIT = 120

# One template, filled once: the excuse is a single spoken sentence.
# {culprit} did {mishap} to {victim}.
TEMPLATE = "{culprit} {mishap} {victim}."
FIELDS = {
    "culprit": "My cat sat on the laptop and sent my boss",
    "mishap": "a blank email called",
    "victim": "final_FINAL_v2",
}


def build_line() -> str:
    """Assemble the excuse from its fixed parts."""
    line = TEMPLATE.format(**FIELDS)
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-{LIMIT}")
    return line


def emit(line: str) -> None:
    """Write exactly the excuse to TARGET, with no trailing newline."""
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main() -> None:
    emit(build_line())


if __name__ == "__main__":
    main()
