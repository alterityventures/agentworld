#!/usr/bin/env python3
"""Debug #4: the REAL junction — new_bytes around j (marker end) shows
what actually got composed between marker and the run-70 heading."""
from pathlib import Path
import re

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
head = raw.decode("utf-8")
MARKER = "## RUN-70 ENTRY MARKER (do not re-append; the append tool gates on this string)"
src = Path.home() / "agentworld/sources/battery-runner/append-notes-r71.py"
srctext = src.read_text()
entry = re.search(r'ENTRY = """(.*?)"""\n', srctext, re.S).group(1)

new = head.replace(MARKER, MARKER + entry, 1)
new_bytes = new.encode("utf-8")
i = head.index(MARKER)
j = i + len(MARKER)
suffix = raw[j:]
tail = new_bytes[len(new_bytes) - len(suffix):]
k = min(len(suffix), len(tail))
for idx in range(k):
    if suffix[idx] != tail[idx]:
        print(f"DIVERGE at {idx}")
        print("  suffix around:", suffix[max(0, idx-30):idx+30])
        print("  tail   around:", tail[max(0, idx-30):idx+30])
        break
else:
    print("identical over overlap; lens:", len(suffix), len(tail))