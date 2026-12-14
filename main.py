#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Excuse You Overslept With".

The program writes one line of text -- the excuse itself -- to entry.txt in
the output directory (/output by default, or MAKEFUN_OUTPUT_DIR when set).
It is deliberately tiny: read it, run it, get one UTF-8 line.
"""
import os

EXCUSE = "I'm not late. My duvet held a referendum at 6am and my legs voted to secede."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    tmp = dst + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    os.replace(tmp, dst)
    print("wrote %s (%d chars)" % (dst, len(EXCUSE)))


if __name__ == "__main__":
    main()
