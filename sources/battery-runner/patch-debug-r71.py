#!/usr/bin/env python3
"""Debug the tail-check: what do the bytes at the marker + after look like?"""
from pathlib import Path

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
MARKER = b"## RUN-70 ENTRY MARKER (do not re-append; the append tool gates on this string)"
i = raw.index(MARKER)
j = i + len(MARKER)
print("byte after marker:", raw[j:j + 6])
print("context:", raw[j - 12:j + 40])
print("marker count:", raw.count(MARKER))