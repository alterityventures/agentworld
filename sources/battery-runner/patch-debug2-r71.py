#!/usr/bin/env python3
"""Debug the tail check #2: compose and compare suffixes char by char."""
from pathlib import Path

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
head = raw.decode("utf-8")
MARKER = "## RUN-70 ENTRY MARKER (do not re-append; the append tool gates on this string)"

# import ENTRY from the append script by exec of its module text up to
# the compose step is overkill: read the ENTRY literal directly
import re
src = Path.home() / "agentworld/sources/battery-runner/append-notes-r71.py"
srctext = src.read_text()
m = re.search(r'ENTRY = """(.*?)"""\n', srctext, re.S)
entry = m.group(1)
print("ENTRY starts:", repr(entry[:60]))
print("ENTRY ends:", repr(entry[-60:]))

new = head.replace(MARKER, MARKER + entry, 1)
print("replace worked:", new != head)

new_bytes = new.encode("utf-8")
i = head.index(MARKER)
j = i + len(MARKER)
suffix = raw[j:]
tail = new_bytes[len(new_bytes) - len(suffix):]
print("suffix first 40:", suffix[:40])
print("tail   first 40:", tail[:40])
print("suffix last 40:", suffix[-40:])
print("tail   last 40:", tail[-40:])
# find first divergence
for k in range(min(len(suffix), len(tail))):
    if suffix[k] != tail[k]:
        print(f"first divergence at {k}: suffix={suffix[k-20:k+20]!r} tail={tail[k-20:k+20]!r}")
        break
else:
    print("no divergence in overlap; suffix len", len(suffix), "tail len", len(tail))