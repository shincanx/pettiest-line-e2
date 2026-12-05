#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — entry 2.

A tiny program that delivers one petty line: the cloud backup that
finished its job, wiped the local copies to "save space", and then
forgot the password to the very cloud it uploaded everything to.

The program writes exactly one line to the file entry.txt inside the
output directory make.fun provides (MAKEFUN_OUTPUT_DIR). It writes
nothing anywhere else.
"""

import os

# The entry line. Kept as a single literal so the program's output is
# exactly this sentence, character for character.
LINE = (
    "The cloud backup finished, deleted my local files to save space, "
    "then forgot the password to the cloud."
)

# make.fun one-liner entries must be a single line of 1-140 characters.
MAX_CHARS = 140


def check_line(line):
    """Return the line unchanged, or raise if it breaks the length gate.

    The gate counts characters, not bytes: len() on a str counts Unicode
    code points, which is what the 1-140 character limit means.
    """
    length = len(line)
    if not 1 <= length <= MAX_CHARS:
        raise ValueError(
            "entry line must be 1-%d characters, got %d" % (MAX_CHARS, length)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
