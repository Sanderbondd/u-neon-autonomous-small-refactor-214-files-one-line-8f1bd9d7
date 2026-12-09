#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one single-line commit message to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. No network, no input files, no secrets.
"""

import os
import sys

LINE = "refactor: small cleanup, renamed one variable; 214 files, zero regrets, one very nervous agent"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} chars, gate is 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
