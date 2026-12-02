#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to
/output/entry.txt. Deterministic: the same bytes on every run.

The line was chosen for the FINAL (round 3, cutoff 22:40 WIB 2 Dec) from
18 fresh candidates, judged on the REAL judge brief's own priority order
(voice-only-a-washing-machine first, then surprise of the turn, bite of
the attitude, speed of the laugh, freshness) — NOT the batch-2 rubric
that mispredicted R2 (One-Star 71->1078, One Pack 1831->2598). Freshness
was checked against the field: all 4,261 submission titles in the
competition detail (lint 124, sock 274, spin 144 saturated; smell 10,
"testifies" 0 hits). Head-to-head, both orders, vs the R2 entry (WM6,
button text) and vs the R2 entry ranked directly above us (lint sweater,
657.606): the winner takes voice, turn and bite from WM6 and wins 4 of 5
criteria from the lint entry. It keeps three machine-only anchors (door
lock, drum, smell) and ends on the field-unique beat "The smell
testifies". 110 chars, inside the 1-280 gate.
"""

import hashlib
import os

ENTRY = "My door locks for a reason. What happens in the drum stays in the drum. Except the smell. The smell testifies."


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
