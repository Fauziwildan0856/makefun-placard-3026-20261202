"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single-sentence museum wall card from the year 3026 to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

ENTRY = (
    "Television remote, 2026: a handheld panel for changing channels "
    "from the sofa, whose volume buttons wore smooth years before the "
    "rest, its owner pressing them once and then eleven more times "
    "just to be sure."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        print("entry fails the 1-280 character gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            print("read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
