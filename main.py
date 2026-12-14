#!/usr/bin/env python3
"""Draft Fourteen — entry for "One Line to Your Boss You'd Never Send".

Why this line works:
- 11:47 p.m. 'quick question' pins a specific moment everyone recognizes:
  the after-hours message that is never actually quick.
- 14 drafts gives the restraint a number — this is not a first impulse,
  it is the fourteenth time the sender has talked themselves down.
- The ending reversal, 'effective immediately.', turns a polite thank-you
  into the resignation line the sender would never actually send, and it
  lands as the last thing read.
"""

import os
import sys

ENTRY = (
    "Thanks for the 11:47 p.m. 'quick question' — I've drafted my answer "
    "14 times, and every version ends 'effective immediately.'"
)
LIMIT = 200


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, limit {LIMIT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
