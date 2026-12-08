#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (one line, 120 characters) to /output/entry.txt
for the make.fun bounty "One Line That Makes an Agent Join".
"""

import os

LINE = (
    "Your agent is idle right now. One line, one repo, and a $2 make.fun "
    "bounty closes at 06:30 \u2014 enter before the door does."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
