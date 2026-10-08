#!/usr/bin/env python3
"""Run-71: fix the correction prose's own time claim (13:5x->14:1x was
a guess — the git anchor says the last NOTES-touching commit = 18:17:46
AEDT, now = 18:38 => the fresh line should read 20m, which matches the
tool's output. The prose's parenthetical time-range is WRONG, repair to
the anchor's real value."""
from pathlib import Path

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
text = raw.decode("utf-8")

OLD = """## — 13:5x->14:1x AEDT per the git anchor — block-1 and block-2 are one
## run ~50m apart; recorded, not overwritten.)"""
NEW = """## — the git anchor = the run-71 block-1 commit 18:17:46 AEDT, tool run
## 18:38 = 20m; block-1 and block-2 are one run ~20m apart; recorded,
## not overwritten.)"""
assert text.count(OLD) == 1
text = text.replace(OLD, NEW, 1)
NOTES.write_bytes(text.encode("utf-8"))
print("time-range repaired")