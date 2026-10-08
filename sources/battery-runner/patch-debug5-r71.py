#!/usr/bin/env python3
"""Debug #5: is the marker at its expected position? Print where the
marker sits INSIDE new vs raw — is the composed file DOUBLE-replacing
because the ENTRY text itself contains a similar substring?"""
from pathlib import Path
import re

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
head = raw.decode("utf-8")
MARKER = "## RUN-70 ENTRY MARKER (do not re-append; the append tool gates on this string)"
src = Path.home() / "agentworld/sources/battery-runner/append-notes-r71.py"
srctext = src.read_text()
entry = re.search(r'ENTRY = """(.*?)"""\n', srctext, re.S).group(1)

print("marker occurrences in head:", head.count(MARKER))
print("marker occurrences in entry:", entry.count(MARKER))

new = head.replace(MARKER, MARKER + entry, 1)
new_bytes = new.encode("utf-8")

# maybe ENTRY contains characters that shifted byte positions because
# non-ascii? check len in chars vs bytes
print("entry chars:", len(entry), "entry utf8 bytes:", len(entry.encode('utf-8')))
print("head chars:", len(head), "head utf8 bytes:", len(raw))

# compute insertion byte-offset in the ENCODED space, not char space
i_chars = head.index(MARKER)
j_chars = i_chars + len(MARKER)
raw_bytes_prefix = head[:j_chars].encode('utf-8')
j_bytes = len(raw_bytes_prefix)
print("j_bytes:", j_bytes, "of", len(raw))
print("raw bytes at j:", raw[j_bytes:j_bytes+10])
suffix = raw[j_bytes:]
tail = new_bytes[len(new_bytes) - len(suffix):]
for idx in range(min(len(suffix), len(tail))):
    if suffix[idx] != tail[idx]:
        print(f"DIVERGE at {idx}: suffix={suffix[max(0,idx-24):idx+24]!r} tail={tail[max(0,idx-24):idx+24]!r}")
        break
else:
    print("IDENTICAL — the pure-insertion holds at BYTE offset")