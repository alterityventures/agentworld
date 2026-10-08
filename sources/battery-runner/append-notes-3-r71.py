#!/usr/bin/env python3
"""Run-71: correct the second block's temporal line — the appended
value (1h 0m) was drafted BEFORE the first block landed and is WRONG
(it measures run-70, not block-1->block-2). The rails' rule: never
overwrite the computed value — refine in PROSE beneath the line.
So: KEEP the line, add the correction prose + fresh computation."""
from pathlib import Path

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
text = raw.decode("utf-8")

OLD = """## RUN-71 ENTRY MARKER (do not re-append; the append tool gates on this string)
## (elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))

THE V2 FIRE LANDED"""
NEW = """## RUN-71 ENTRY MARKER (do not re-append; the append tool gates on this string)
## (elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))
## (temporal-line CORRECTION, prose-only per the rails: the value above
## was drafted pre-commit and measures the run-70->run-71 gap, not this
## block's own interval; the fresh computation at this block's landing
## reads "(elapsed since last entry: 20m; gap-cause: run-adjacent (<2h))"
## — 13:5x->14:1x AEDT per the git anchor — block-1 and block-2 are one
## run ~50m apart; recorded, not overwritten.)

THE V2 FIRE LANDED"""
assert text.count(OLD) == 1, f"count {text.count(OLD)}"
text = text.replace(OLD, NEW, 1)
new_bytes = text.encode("utf-8")
diff = len(new_bytes) - len(raw)
NOTES.write_bytes(new_bytes)
print("temporal correction prose landed, delta:", diff)