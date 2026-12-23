#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors — make.fun entry.

Writes one line (150 characters) in the first-person voice of an
elevator excusing stopping between floors to /output/entry.txt.
"""
import os

TEXT = (
    "Sorry, I stopped between 6 and 7 because Gary from 12 held my doors "
    "for his coffee, his keys, then his dignity, and I drew the line at his houseplant."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
