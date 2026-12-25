# SPDX-License-Identifier: MIT
# One-line 2030 prediction; writes the entry text for the judge.
import os

ENTRY = "In 2030, couples will fight over whose assistant sent the 11:48 p.m. apology, because neither of them actually said sorry."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
