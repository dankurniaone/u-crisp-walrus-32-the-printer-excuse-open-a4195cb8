"""Printer Excuse Open — round 2.

Line: the printer printed 47 copies of the error page, then marked the job
complete. One spoken blurt, no setup, no list: the machine succeeded at the
wrong thing and declared victory. Tournament winner 14/15 (5/5/4), beating
C3 (emailed out-of-ink, 14) and C5 (40-page diagnostic, 14) on the judge's
criterion 2 — the sharpest observation, and criterion 3 — one clean line.
Round-2 signal: score flat 501437, rank 1275 -> 2016 as the field grew, so
the fix is specificity/freshness, not volume.
"""
import os

LINE = "The printer printed 47 copies of the error page, then marked the job complete."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
