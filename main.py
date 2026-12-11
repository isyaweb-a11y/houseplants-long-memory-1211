#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line to /output/entry.txt (1-200 chars, UTF-8): the note a
neglected houseplant leaves for the person who forgot to water it.
Stdlib only.

The voice: polite on the surface, cutting underneath. The plant is not
shouting; it is keeping score, and it has chosen a very orderly way to
show the damage — leaf by leaf, in alphabetical order.
"""

import os

ENTRY = (
    "Lovely of you to remember I exist. My leaves have started drooping "
    "in alphabetical order, just so you can watch the progress."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
