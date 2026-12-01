#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one single-line defense of a strange food combination (under 200
characters) to /output/entry.txt (or output/entry.txt when /output is not
writable).
"""

import os

ENTRY = "Cold pizza dunked in hot chocolate: the cocoa re-melts the cheese, the crust turns churro-crisp, and Naples suddenly owes Mexico an apology."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space, and one line defending a weird food combination.
assert 1 <= len(ENTRY) <= 199, "entry outside the sealed 1-199 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
