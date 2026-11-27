#!/usr/bin/env python3
"""One-Line Office Jokes entry for make.fun.

Writes a single office joke line to /output/entry.txt.
Pure Python standard library, deterministic, no network.
"""

import os

JOKE = "I put 'per my last email' in my out-of-office reply so the office can argue with itself while I'm gone."


def main():
    # The gate only accepts 1-199 characters on a single line: fail loudly
    # here instead of shipping an invalid entry.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 199, "joke must be one line of 1-199 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
