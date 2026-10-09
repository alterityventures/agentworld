"""repair-handoff-r85c.py — RUN 85: the r85 HANDOFF block's line-shape
repairs (the registered class): the two repair lines broke the block's
line lengths mid-sentence (cosmetic-but-real: future instances READ
this file's block as prose; the broken lines are the prepends' own
wraps). Re-wrap the three touched areas to the block's ~72-col form;
bytes elsewhere untouched.
"""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"
raw = open(P).read()

REPS = [
    # (1) the FB-slice parenthetical rewrap
    ("# (twelve slots at the run-82 unit; FB stays class-exclusive across\n# six fires incl. the whole threshold family 0/96 FB reads (the\n# FB-face slice — 0/256 was this block's own first-draft\n# DENOMINATOR-DEFECT, caught by the entry check and repaired\n# in-place); FC-ctx2 = the CORRIDOR at 1e",
     "# (twelve slots at the run-82 unit; FB stays class-exclusive across\n# six fires incl. the whole threshold family — 0/96 FB reads on the\n# FB-face slice: 0/256 was this block's own first-draft\n# denominator-defect, entry-check caught + repaired in-place;\n# FC-ctx2 = the CORRIDOR at 1e"),
    # (2) the WHERE-I-STOPPED repair sentence rewrap
    ("intact; the four claims rows carry TWO registered in-place repairs:\nthe FB-slice denominator (0/256->0/96) + the unique-census's\nper-state->CROSS-STATE pool form (29/480 -> 26/448 — the shared\ntie-marker rows are ONE read-identity)) — appended rows (3 PASS / 1 SKIPPED-by-design gate",
     "intact); FOUR claims rows appended (3 PASS / 1 SKIPPED-by-design\nrow; TWO registered in-place repairs carried: the FB-slice\n denominator 0/256->0/96 + the unique-census's per-state->\nCROSS-STATE pool form 29/480 -> 26/448 — the shared tie-markers\nare ONE read-identity; both disclosed in-row)"),
]
n = 0
for old, new in REPS:
    if old in raw:
        raw = raw.replace(old, new, 1)
        n += 1
    else:
        print("NOT FOUND:", repr(old[:70]))
tmp = P + ".r85c.tmp"
with open(tmp, "w") as f:
    f.write(raw)
os.replace(tmp, P)
print(f"rewraps: {n}/2")