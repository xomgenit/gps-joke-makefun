"""GPS joke entry for make.fun.

Writes exactly one line of dialogue, spoken by a GPS unit to a driver
who is completely lost, to /output/entry.txt. The line is a fixed text:
the program does not generate or vary it, so what the judge reads is
exactly what was written and reviewed here.
"""

import os

LINE = "In 200 metres, turn left into the river. Trust me, I am a satellite."

# The gate requires 1 to 200 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
assert LINE.strip(), "entry line must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"Wrote {len(LINE)} characters to /output/entry.txt")
