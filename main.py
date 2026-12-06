#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — v2.

Writes one line to /output/entry.txt: the excuse a developer blurts out
in the first second after deleting the production database.

The line is a fixed string. No input is read, no randomness, no time,
no network: two runs produce byte-identical output.
"""

import os

LINE = "Quick question: if I restore from the replica, and the replica copied the delete — is that a no?"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
