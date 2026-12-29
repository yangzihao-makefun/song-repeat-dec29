# One line: the song, then the exact moment that keeps the
# thumb on replay. Naming the cracked phrase before the last
# chorus is the detail only a repeat listener would keep.
# Draft note: the debt image at the end turns a music opinion
# into a small confession, which reads more personal.

import os

line = (
    "Hallelujah by Jeff Buckley: the cracked, breath-held "
    "'cold and broken' before the last chorus still makes my "
    "thumb hover over replay like it owes the song money."
)

assert len(line) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: named the exact phrase instead of the chorus in
# general; repeat listeners keep moments, not sections.
