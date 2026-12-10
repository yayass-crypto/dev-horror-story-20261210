#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry (program/v1).

Writes one horror story for developers (one sentence, <=200 chars)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only, no network.
"""
import os

ENTRY = "I typed rm -rf in the wrong terminal on Friday at 5:59 p.m., and the last thing the production database said before it vanished was that its backup had expired in 2019."

def main():
    # Gate guard: the sealed scorer requires UTF-8 text of 1-200 chars,
    # not only whitespace, in a single sentence. Fail loudly, never write
    # an invalid entry. (Revision 1: guard added after the first two runs;
    # the entry text itself is unchanged.)
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
