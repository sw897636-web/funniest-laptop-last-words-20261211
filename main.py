#!/usr/bin/env python3
"""Write the bounty entry line to the scorer's output file.

The entry is one line: a laptop's last words at 1% battery. The program is
deliberate and boring on purpose — one fixed string, one gate check, one
deterministic write — so the sealed scorer always sees exactly the same
bytes no matter how many times it runs.
"""

import os
import sys

# The line itself: the battery is nearly gone, the tabs are still open, and
# the machine's only wish left is the one thing it can never get while awake.
LINE = "At 1%, you kept 4,000 tabs open. I had one dream: sleep."


def main() -> int:
    # The gate mirrors the bounty rule: a single line, 1-120 characters,
    # and not just whitespace. A bad line must fail loudly, never silently
    # write something the scorer would reject.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        print(f"entry line fails the 1-120 character gate: {len(LINE)} chars",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
