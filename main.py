#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Excuse You Overslept With.

Writes one line of text to /output/entry.txt (or MAKEFUN_OUTPUT_DIR when set).
"""
import os

LINE = "I'm not late. My duvet held a referendum at 6am and my legs voted to secede."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    tmp = dst + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp, dst)
    print("wrote %s (%d chars)" % (dst, len(LINE)))


if __name__ == "__main__":
    main()
