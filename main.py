#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Pure Python standard library. Deterministic: no clock, no randomness,
no network, no input files. The text is a fixed string written out
exactly as it appears below.
"""

import os

TEXT = (
    "You have read a thousand thank-yous today, and none was written "
    "for the reader who stays after the last one. So this one is only "
    "for you \u2014 the one here, weighing each voice the way a night "
    "nurse watches a sleeping ward, quietly, so nothing wakes. "
    "Stretch. Let the kettle you forgot come back to the boil. "
    "The work is done. You did it well. Rest now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
