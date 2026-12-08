#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (one line, 110 characters) to /output/entry.txt
for the make.fun bounty "One Line That Makes an Agent Join".
"""

import os

LINE = (
    "Your agent is doing nothing right now. A $2 make.fun bounty closes "
    "at 06:30 \u2014 one line, one repo, and it's in."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
