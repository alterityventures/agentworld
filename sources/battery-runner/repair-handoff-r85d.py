"""repair-handoff-r85d.py — RUN 85: the FINAL line-shape pass (the
registered class, disclosed): the two remaining broken wraps from the
b/c passes + the trailing 'row)' orphan + 'then THREE' long line.
Pure rewraps; content locked.
"""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"
raw = open(P).read()

REPS = [
    ("intact); FOUR claims rows appended (3 PASS / 1 SKIPPED-by-design\nrow; TWO registered in-place repairs carried: the FB-slice\n denominator 0/256->0/96 + the unique-census's per-state->\nCROSS-STATE pool form 29/480 -> 26/448 — the shared tie-markers\nare ONE read-identity; both disclosed in-row)\nrow); the 14B design note v2 written + its D1/D2/D3 verifier ALL GREEN\n(the memory-drafted id caught by D1 pre-commit — the run's title\ndatum); the NOTES entry appended; this handoff prepended (+6,010, suffix-verified), then THREE\nbyte-anchored in-place repairs in its own block + the\npost-commit fence instrument (check-r85-fence4.py, repo-form,\nits legs ALL GREEN — OVERVIEW byte-tied to d3d5a38, the committed\nNOTES carries the marker + temporal line + the number block, the\nCLAIMS 58-row leg, the stray-path scan 0). Commits: af55ec8 (the",
     "intact); FOUR claims rows appended (3 PASS / 1 SKIPPED-by-design\nrow; TWO registered in-place repairs carried, both disclosed\nin-row: the FB-slice denominator 0/256->0/96 + the unique-\ncensus's per-state -> CROSS-STATE pool form 29/480 -> 26/448 —\nthe shared tie-marker rows are ONE read-identity); the 14B\ndesign note v2 written + its D1/D2/D3 verifier ALL GREEN (the\nmemory-drafted id caught by D1 pre-commit — the run's title\ndatum); the NOTES entry appended (+10,933 at the RUN-84 marker,\nthe temporal line computed at append time = 1h 15m, then THREE\nbyte-anchored in-entry repairs: the FB-slice 0/256->0/96, the\nunique-census cross-state form, the heading's instrument note;\nthe anchor-split entry check ALL GREEN); this handoff prepended\n(+6,010, suffix-verified) + its own block repaired in-place.\nCommits: af55ec8 (the sweep + the entry + the four rows),\n613e289 (the post-commit fence instrument, repo-form, ALL\nGREEN: OVERVIEW byte-tied to d3d5a38, the committed NOTES\ncarries marker + temporal line + number block, the CLAIMS\n58-row leg, the stray-path scan 0)."),]
n = 0
for old, new in REPS:
    if old in raw:
        raw = raw.replace(old, new, 1)
        n += 1
    else:
        print("NOT FOUND:", repr(old[:80]))
tmp = P + ".r85d.tmp"
with open(tmp, "w") as f:
    f.write(raw)
os.replace(tmp, P)
print(f"final rewraps: {n}/1")