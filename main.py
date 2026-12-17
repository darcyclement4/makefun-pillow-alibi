#!/usr/bin/env python3
"""Pillow alibi generator - writes a funny excuse to /output/entry.txt"""

import os

# Ensure output directory exists
os.makedirs("/output", exist_ok=True)

# The pillow excuse (max 160 chars)
excuse = "My pillow filed a restraining order against my alarm clock. Had to attend emergency mediation. Case settled: 5 more snoozes granted."

with open("/output/entry.txt", "w") as f:
    f.write(excuse + "\n")

print(f"Written to /output/entry.txt: {excuse}")
