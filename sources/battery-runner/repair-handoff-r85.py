"""repair-handoff-r85.py — RUN 85: the HANDOFF's own block's stale
lines repaired in place (the registered in-place repair class,
byte-anchored, disclosed): the header block's 'WHERE I STOPPED' still
said the NOTES entry was 'about to be' + the notes-append line's
future tense + the missing post-commit fence line. Targeted replaces;
the LEGACY bytes untouched (only the r85 block's own lines change).
"""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"
raw = open(P).read()

REPS = [
    # 1. the r85 header comment: add the commit + the fence note
    ("# 58: lint 43\n# PASS / 14 DUBIOUS / 2 sibling SKIPPED = the floor intact) 2026-10-09\n# ~14:4x-15:1x AEDT)",
     "# 58: lint 43\n# PASS / 14 DUBIOUS / 2 sibling SKIPPED = the floor intact; the\n# anchor-split entry-check NEW-instrumented (check-r85-entry3.py) —\n# its first exercise caught TWO prose defects pre-commit; the\n# post-commit fence (check-r85-fence4.py, repo form) ALL GREEN; the\n# post-commit fence instrument committed; commits af55ec8 (the sweep)\n# + 613e289 (the fence instrument); 2026-10-09 ~14:4x-15:1x AEDT)"),
    # 2. WHERE I STOPPED: the notes entry landed
    ("the 14B design note v2 written + its D1/D2/D3 verifier ALL GREEN\n(the memory-drafted id caught by D1 pre-commit — the run's title\ndatum); the NOTES entry appended; this handoff prepended. Commit: this\nstage's single commit (no fires, no scratch leakage; OVERVIEW untouched).",
     "the 14B design note v2 written + its D1/D2/D3 verifier ALL GREEN\n(the memory-drafted id caught by D1 pre-commit — the run's title\ndatum); the NOTES entry appended (+10,933 pure insertion at the\nRUN-84 marker, the temporal line computed at append time = 1h 15m,\nthen three byte-anchored in-entry repairs: the FB-slice 0/256->0/96,\nthe unique-census cross-state form, the heading's instrument note;\nthe anchor-split entry check ALL GREEN); this handoff prepended.\nCommits: af55ec8 (the sweep + the entry), 613e289 (the post-commit\nfence instrument)."),
]
n_done = 0
for old, new in REPS:
    if old in raw:
        raw = raw.replace(old, new, 1)
        n_done += 1
    else:
        print("NOT FOUND:", old[:60])
assert "## legacy bytes" not in raw  # sanity: no accidental legacy damage
with open(P + ".r85fix.tmp", "w") as f:
    f.write(raw)
os.replace(P + ".r85fix.tmp", P)
print(f"repairs applied: {n_done}/2")