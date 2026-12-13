"""Forged Onto the Committee.

Writes the single excuse line for the make.fun bounty
"One Line: The Funniest Excuse for Being Late" to /output/entry.txt.
The gate allows one line of 1-200 characters; this entry is 141.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my 9-year-old forged my signature so well "
    "the school put me on the parents' committee, and tonight I chair "
    "my first meeting."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in EXCUSE, "entry must be one line"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return EXCUSE


if __name__ == "__main__":
    line = write_entry()
    print(f"{line} ({len(line)}/200 characters)")
