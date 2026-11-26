#!/usr/bin/env python3
"""Pump This Bounty entry.

Writes exactly one funny line (under 200 characters) to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network, no input.
"""

import os

LINE = "This bounty isn't a rug pull, it's a pump — $2 for one funny line, no whitepaper, no roadmap, enter now, before this joke becomes the funniest thing here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
