#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Wallet horoscope for next week.

Writes one line — next week's horoscope for a crypto wallet — to
entry.txt inside the output directory. Deterministic: the same bytes
on every run. Standard library only, no network, no environment
secrets, no arguments needed.
"""
import os
import sys

# The line is a horoscope with the wallet as a bad partner: it gains just
# enough to keep you, then loses just enough to make you regret staying.
# Nineteen words, 103 characters — inside the 20-word, 140-char limits.
ENTRY = "Next week your wallet gains just enough to keep you, then loses just enough to make you regret staying."
assert len(ENTRY) <= 140 and len(ENTRY.split()) <= 20


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(dest, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "entry.txt does not match ENTRY"
    return 0


if __name__ == "__main__":
    sys.exit(main())
