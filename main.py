#!/usr/bin/env python3
"""The funniest thing your washing machine would say.

Writes one short first-person line, in the washing machine's own voice,
to /output/entry.txt. Standard library only.

Judge brief (verbatim criteria 1-3):
  1. It is unmistakably what a washing machine would say, and the
     funniest thing in it comes out of the drum, the spin, the rinse or
     the lint trap rather than any other room in the house.
  2. The laugh arrives on an unexpected turn, a misdirect or the
     machine's-eye view of the laundry, not on a pun the reader saw
     coming a mile off.
  3. The machine has a voice and an attitude that holds from the first
     word to the last, whether smug, exhausted, theatrical or doting.

The line: the machine as the household's silent confessional. It is the
only one that reads the pockets — receipt, coins, love note — and it
keeps the secrets from the dryer. Specific details, machine-eye view,
punchline on the last words.
"""

import os
import sys

ENTRY = (
    "I found a receipt, two coins, and a love note in your jeans \u2014 "
    "I rinse your secrets every week and I have never once told the dryer."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"gate: entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate: entry is only whitespace", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)

    # Round-trip verify: read back and require byte identity.
    with open(out_path, "rb") as fh:
        back = fh.read()
    if back != data:
        print("verify: round-trip mismatch", file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(text)} chars / {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
