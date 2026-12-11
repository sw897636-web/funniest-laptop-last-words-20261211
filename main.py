#!/usr/bin/env python3
"""Entry for the make.fun bounty: the funniest one-line thing a laptop
said before dying.

The joke is a tiny tragedy told in two beats. First the accusation:
the owner kept four thousand browser tabs open, a very human kind of
excess. Then the confession: the machine, for all its memory and
processing power, only ever wanted one simple thing. It never says
what the dream was, and that restraint is the punchline -- the reader
fills in sleep, rest, or finally being allowed to close something.

The program is deliberately deterministic: every run writes exactly
the same single line to entry.txt inside the output directory named
by MAKEFUN_OUTPUT_DIR, falling back to /output. No randomness, no
clock, no network, standard library only.
"""

import os

ENTRY_LINE = "You had 4,000 tabs open. I had one dream."


def main():
    # Guard the one-line contract: the entry must stay a single line,
    # so refuse to write anything that smuggles in a line break.
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("entry must be exactly one line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
