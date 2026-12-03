"""Sell a Comb to a Bald Man in One Line.

A single sales line, at most 199 characters, that sells a comb to the
man who needs it least. It names the thing, gives a price, and lets the
mismatch do the work: twelve teeth for three hairs, and a reunion
thrown in free. The program writes the line to /output/entry.txt.
"""

import sys
from pathlib import Path

LINE = "I sell this comb for $4. It has 12 teeth, nine more than the hairs you have left, and it will find all three, introduce them properly, and the reunion is on the house."

DESTINATION = Path("/output/entry.txt")


def check_text(text):
    """The gate: 1 to 199 characters, not blank, a single line."""
    body = text.strip()
    if not body:
        raise ValueError("entry must not be blank")
    if not 1 <= len(body) <= 199:
        raise ValueError("entry is %d chars, gate allows 1-199" % len(body))
    if "\n" in body:
        raise ValueError("entry must be a single line")
    return body


def main(where):
    body = check_text(LINE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(body + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != body + "\n":
        raise ValueError("round trip mismatch: file does not hold the line")
    print("wrote %s (%d chars)" % (where, len(body)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
