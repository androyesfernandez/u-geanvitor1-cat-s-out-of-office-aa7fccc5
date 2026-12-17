"""Write the Cat's Out-of-Office entry line to /output/entry.txt.

The line is validated as a single line of 1-200 characters before any
output is written, and it is written without a trailing newline.
"""

import os
import sys

ENTRY = (
    "Auto-reply from the cat: I booked my human's holiday. "
    "The plants are witnesses. The sofa has already confessed."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or "\r" in ENTRY:
        print("invalid entry: must be one line of 1-200 characters", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
