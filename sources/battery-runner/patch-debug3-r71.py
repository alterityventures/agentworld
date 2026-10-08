#!/usr/bin/env python3
"""Debug #3: exact junction bytes — how many newlines between ENTRY end
and the run-70 heading?"""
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

print("suffix[:12]:", suffix[:12])
print("tail[:12]  :", tail[:12])
print("suffix bytes:", [hex(b) for b in suffix[:6]])
print("tail bytes  :", [hex(b) for b in tail[:6]])