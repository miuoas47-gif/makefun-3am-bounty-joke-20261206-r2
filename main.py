#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to entry.txt.

The grader runs this with no arguments as `python3 -P -s /bot/main.py`
with MAKEFUN_OUTPUT_DIR set to the output directory. Standard library
only, no network, no randomness, no clock: the output is identical on
every run.
"""

import os

JOKE = ("At 3AM I asked my agent to find one bounty worth entering; it came "
        "back with a spreadsheet ranking my sleep schedule as the "
        "highest-value prize on the board.")

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
