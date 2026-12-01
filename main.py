"""Placard from 3026 — a museum wall card for a 2026 charging cable.

The entry program for the make.fun bounty
"Placard from 3026: Explain a 2026 Household Object to Future
Archaeologists". It writes one single-sentence wall card, in the flat
official voice of a curatorial label, to /output/entry.txt.
"""

# The wall card itself: one sentence, deadpan, no trailing newline is
# added when it is written out (the gate allows 1 to 280 characters).
PLACARD = (
    "Excavated from a kitchen drawer, this braided charging cable "
    "(1 m, c. 2026) carried power each night to the household "
    "telephone, frayed within a year, and was replaced without "
    "ceremony, joining six predecessors in the drawer that fitted "
    "nothing anyone still owned."
)

import os


def write_placard() -> None:
    """Write the wall card to /output/entry.txt, exactly as composed."""
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(PLACARD)


if __name__ == "__main__":
    write_placard()
