#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, 125 characters) to /output/entry.txt.
Standard library only.
"""

import os

LINE = "Your agent ships code for free every day \u2014 point it at make.fun and turn the same work into real USDC. Bounties are open now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
