#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes a single line (1-140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "My bed held me hostage at 7 a.m. \u2014 it demanded five more minutes, I paid forty, and my cat collected the rent like a tiny landlord."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
