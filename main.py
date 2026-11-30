#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun program/v1 entry.

Writes a single original one-line excuse to /output/entry.txt.
No network, no model calls, no input: the line is fixed in this file.
"""

import os

EXCUSE = "My cat sat on the laptop and sent my boss a blank email called final_FINAL_v2."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the sealed scorer requires 1-120 characters of UTF-8
    # text, not only whitespace. Fail loudly here instead of shipping
    # an entry the gate would refuse.
    if not (1 <= len(EXCUSE) <= 120) or not EXCUSE.strip():
        raise ValueError(f"excuse is {len(EXCUSE)} characters, must be 1-120")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the excuse and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
