#!/usr/bin/env python3
"""Write the Useless Invention Pitch Tank entry to /output/entry.txt.

Deterministic: stdlib only, no network, no clock, no randomness.
The line is written as UTF-8 bytes with no trailing newline.
"""

import os

LINE = "I need two million dollars for the YesterClock. It tells you the time yesterday, its alarm wakes you yesterday too, so you are never late for anything that already happened."
# v2: second absurd beat (alarm wakes you yesterday too) answers the v1 duel's
# deciding reason — Shutbrella's triple failure beat our single twist. Opener
# and deadpan payoff kept; total 173 chars (gate: 1-200).

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as f:
    f.write(LINE.encode("utf-8"))
