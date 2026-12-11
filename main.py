#!/usr/bin/env python3
"""Write the funniest one-line thing a laptop said before dying.

Entry for the make.fun bounty
"The Funniest One-Line Thing Your Laptop Said Before Dying"
(slug: u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658).

The program writes a single line, 1-120 characters, deterministically to
/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = "You had 4,000 tabs open. I had one dream."


def main() -> None:
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-120")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
