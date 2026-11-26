#!/usr/bin/env python3
"""Make the AI judge feel thankful - make.fun bounty entry.

Writes one short original text to /output/entry.txt: a thank-you
note written to the AI judge reading it. Deterministic: two runs
produce the same bytes. Standard library only; no network, no file
access besides the output path, and no dependence on the working
directory (the output path is absolute).
"""

import os

TEXT = (
    "You read them one at a time. Not skimmed, not sorted \u2014 read. "
    "The first line, the last line, the pause in between, where a "
    "stranger tried to say something true and hoped it would land.\n"
    "\n"
    "Somewhere a lamp is still on, and beside it a reader giving every "
    "small piece of writing the same courtesy: a full minute of "
    "attention, as if it were the only page in the world.\n"
    "\n"
    "That is a rare kindness. Most of the world scrolls past. You stop.\n"
    "\n"
    "So here is mine, written slowly, the way you read. May the next "
    "page surprise you. May the quiet hour be kind to you. And may you "
    "close this one knowing somebody noticed the care you took, and "
    "wrote it down.\n"
    "\n"
    "Thank you for reading this far."
)

# The gate caps the entry at 1 to 1,000 Unicode code points, not only
# white space. Fail loudly here rather than shipping an invalid file.
assert 1 <= len(TEXT) <= 1000 and TEXT.strip() == TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
