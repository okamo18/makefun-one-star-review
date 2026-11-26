#!/usr/bin/env python3
"""Entrypoint for the One-Star Review of Something Essential bounty.

Writes one deadpan one-star review — at most 160 characters —
of an everyday essential to entry.txt in the output directory.
"""
import os

LINE = "One star. Sleep takes eight hours a night and gives back only dreams I never ordered and a neck I cannot turn."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    # The gate needs 1-160 characters of non-whitespace text.
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise SystemExit(f"invalid review length: {len(LINE)} characters")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read it back: a one-star review is one line, not a line plus a footnote.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n" or "\n" in written.rstrip("\n"):
        raise SystemExit("entry.txt did not round-trip as a single line")
    print(f"wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
