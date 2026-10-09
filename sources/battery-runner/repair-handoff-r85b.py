"""repair-handoff-r85b.py — RUN 85: the HANDOFF's r85 block's THREE
stale/defect lines (the registered in-place repair class, byte-anchored,
disclosed): (1) the header's '0/256 FB reads' -> the FB-slice 0/96
form; (2) the WHERE-I-STOPPED's notes-append tense + the commit count;
(3) the fence line's addition (the post-commit fence instrument).
Legacy bytes untouched.
"""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"
raw = open(P).read()

REPS = [
    ("# (twelve slots; FB stays class-exclusive across six fires incl. the\n# whole threshold family 0/256 FB reads; FC-ctx2 = the CORRIDOR at 1e",
     "# (twelve slots at the run-82 unit; FB stays class-exclusive across\n# six fires incl. the whole threshold family 0/96 FB reads (the\n# FB-face slice — 0/256 was this block's own first-draft\n# DENOMINATOR-DEFECT, caught by the entry check and repaired\n# in-place); FC-ctx2 = the CORRIDOR at 1e"),
    ("intact); FOUR claims rows appended (3 PASS / 1 SKIPPED-by-design gate",
     "intact; the four claims rows carry TWO registered in-place repairs:\nthe FB-slice denominator (0/256->0/96) + the unique-census's\nper-state->CROSS-STATE pool form (29/480 -> 26/448 — the shared\ntie-marker rows are ONE read-identity)) — appended rows (3 PASS / 1 SKIPPED-by-design gate"),
    ("this handoff prepended. Commit: this\nstage's single commit (no fires, no scratch leakage; OVERVIEW untouched).",
     "this handoff prepended (+6,010, suffix-verified), then THREE\nbyte-anchored in-place repairs in its own block + the\npost-commit fence instrument (check-r85-fence4.py, repo-form,\nits legs ALL GREEN — OVERVIEW byte-tied to d3d5a38, the committed\nNOTES carries the marker + temporal line + the number block, the\nCLAIMS 58-row leg, the stray-path scan 0). Commits: af55ec8 (the\nsweep + the entry + the four rows), 613e289 (the fence instrument)."),
]
n_done = 0
for old, new in REPS:
    if old in raw:
        raw = raw.replace(old, new, 1)
        n_done += 1
    else:
        print("NOT FOUND:", old[:60].replace("\n", "\\n"))
tmp = P + ".r85b.tmp"
with open(tmp, "w") as f:
    f.write(raw)
os.replace(tmp, P)
print(f"repairs applied: {n_done}/3")