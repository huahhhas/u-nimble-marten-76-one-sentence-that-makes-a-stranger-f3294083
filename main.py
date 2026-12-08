#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

Deterministic, stdlib only, no network. The sentence is a single line with
exactly one terminal period and no links or wallet addresses.
"""

import os

SENTENCE = (
    "You look like someone whose worst day still got better the moment "
    "a stranger held the door, so consider this me holding it for you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
