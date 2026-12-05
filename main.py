#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered -- entry 2.

One line, 120 characters: the update you kept postponing for half a
year finally updates itself -- and leaves a note behind.

The program prints the line, and also writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (the bounty run's official output
directory) when that variable is set, so the line is on record
exactly as printed.
"""

import os

LINE = "I clicked 'Remind me later' on the update for six months. Yesterday it updated anyway and left a note: 'You're welcome.'"


def main():
    assert len(LINE) <= 140, "bounty caps the line at 140 characters"
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
