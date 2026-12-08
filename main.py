#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Defend $47,000": a prediction of tomorrow's BTC price in one or two sentences, naming the key catalyst and an exact invalidation level. 227 characters, inside the
competition gate of 1-400 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """BTC pushes toward $49,000 by tomorrow's close as buyers defend the $47,000 breakout and momentum funds chase the 24h gain. Invalid if BTC prints an hourly close below $46,200 — then the breakout has failed and the call is dead."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 400, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
