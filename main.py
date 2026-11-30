#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to
/output/entry.txt. Deterministic: the same bytes on every run.

The line was chosen by gate-then-rank from 18 candidates: a binary-rubric
gate on the judge brief's five criteria, then a swapped pairwise
round-robin on the 8 finalists. The winner (12-2) turns the unbalanced-load
thump into a tantrum with a direct scold at the end; the sock-count,
red-sock and quick-wash angles were measured and lost.
"""

import hashlib
import os

ENTRY = "That thumping is me throwing a tantrum because you put one towel in and called it a load. Balance me, coward."


def main():
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {len(text)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
