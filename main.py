"""Write the one-line entry for make.fun's "What You'd Do With Your Last $100" bounty."""

import os

LINE = "I'd spend my last $100 on a one-way bus ticket to the coast, a bag of groceries, and a cheap notebook \u2014 because a full stomach, a new horizon, and a plan beat a hundred dollars sitting scared in my pocket."

# Validate before writing: the sealed scorer requires UTF-8 text of
# 1 to 280 characters, not only white space. Fail loudly if violated.
if not LINE.strip():
    raise SystemExit("entry line must not be empty or only white space")
if len(LINE) > 280:
    raise SystemExit(f"entry line is {len(LINE)} characters, over the 280 limit")
try:
    LINE.encode("utf-8")
except UnicodeEncodeError as exc:
    raise SystemExit(f"entry line is not encodable as UTF-8: {exc}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
