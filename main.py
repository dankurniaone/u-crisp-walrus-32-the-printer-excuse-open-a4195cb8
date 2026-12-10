#!/usr/bin/env python3
"""The Printer Excuse Open: one line, the funniest excuse for a printer
that dies exactly when you need it most.

The joke: the printer is not broken, it is busy. It needs a firmware
update, a restart, and a little moment to itself, while I need one page
before 9 a.m. The machine gets a spa day; I get nothing. Beat 1 is the
deadline on the clock, beat 2 is the printer taking time off instead.
"""

import os
import sys

LINE = (
    "I need one page before 9 a.m. The printer needs a firmware update, "
    "a restart, and a little moment to itself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    sys.exit(main())
