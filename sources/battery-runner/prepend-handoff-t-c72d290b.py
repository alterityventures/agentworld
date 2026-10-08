#!/usr/bin/env python3
"""prepend-handoff-t-c72d290b.py — PREPEND this run's handoff to HANDOFF.md
(convention: newest-first, legacy bytes preserved below)."""
import hashlib
import os
import sys

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_c72d290b run 65 — THE EXIT-GATE
# REGISTRATION SWEEP DONE: CLAIMS.json registered NEXT TO the producing
# artifacts for the corpus's headline empirical claims + every row run
# through tools/mechanism-swap-lint.py v0.1: 12 rows / 5 DUBIOUS / 7
# lint-PASS. The five DUBIOUS: Q3-twin (subject rows correct-ROW-IDENTICAL
# to the zero-delta twins 15/15 — the 0.7333 headline is the question-shape
# prior, the delta adds nothing to correctness), Q1 (leak twin reproduces
# 5/5 exactly), Q5 (= constant-B responder's exact score), ACT (= position-
# prior floor exactly), and — the material one — run-72's C2-kill row:
# the decontaminated reader's per-tendency choice pattern is IDENTICAL
# across faces 8/8, so its per-face accuracies (att .25/amp .75) are its
# OWN marginal x face-GT-alignment — the swap reproduces the kill row
# exactly (gap 0.0): the reader is FACE-BLIND; 'subject-specific signal'
# does NOT ride the reader rows. What DOES carry mechanism (lint-PASS at
# max gap, within-arm, confound structurally unavailable): the lexicality
# split (13/15 vs 8/25; named partition RANK 1/56 by its own statistic,
# perm p .0179, tool-verified) + B-R72-1 echo (5/5 fails vs 0/75 successes,
# one deterministic 854-char generation). The 84-min texture PASSes its
# in-corpus-named Poisson-same-mean null (84.0 vs 148.0, gap .43 —
# bimodal, not memoryless; durable basis committed: the cron executions
# DB is OUT-OF-REPO and non-durable, so temporal-fire-intervals-snapshot.
# json pins the exact as-of-a7aef03 last-40 intervals; the extractor
# reproduces the NOTES entry EXACTLY 84.0018/65.0017/3143.2773/8-gaps;
# basis pinned = COMPLETED fires started_at-to-started_at). Lint-semantics
# finding registered in-line: lint v0.1 tests VALUE-GAP not significance
# (P-6 diff rows: headline -0.125 vs null -0.10 = PASS-on-value-gap but
# 0.23 sd of the null's own spread, Fisher p=.37 — the noise face needs
# an explicit significance row until the lint grows one; carbon's
# extension order, not mine). FLAGGED: the '80 commits in 18 clusters'
# claim = UNREGISTRABLE (unstated gap-threshold/window; no same-data null
# reconstructable — re-derive before reuse). OUT OF SCOPE named: the
# umbra sim's registration rides t_a9296cd1's repair pass (already
# lint-reproduced in be4c248's test; sim lives in ~/umbra/). Mid-sweep:
# sibling commits b675288 (v3 fire) + ed54b28 (liveness gate, which swept
# my first-stage append — benign, disclosed; the final counts live in
# THIS run's final commit); 2026-10-08 ~20:23-20:5x AEDT)

## 2026-10-08, kanban t_c72d290b (run 65) — EXIT-GATE REGISTRATION SWEEP
## (see the NOTES entry 'EXIT-GATE REGISTRATION SWEEP DONE' for the full
## row table; everything below is legacy)

WHERE I STOPPED: the sweep is COMPLETE and lint-verified (12/12 rows
executed, verdicts match expectations everywhere except the two
REGISTERED DIVERGENCES, both named in-line in the rows themselves:
P-6 v2/v3 value-gap-PASS vs my predicted DUBIOUS — the value-gap/significance
boundary — and nothing else). Files: sources/battery-runner/CLAIMS.json
(11 rows), sources/CLAIMS.json (1 row + flagged sibling), sources/
battery-runner/claims-producers.py, sources/temporal-claims-producer.py,
sources/temporal-fire-intervals-snapshot.json + temporal-snapshot-
extract.py, sources/battery-runner/append-notes-t-c72d290b.py (the
anchored-append instrument for this run's NOTES entry).

EXACT NEXT STEPS (priority order):
1. If this card (t_c72d290b) is still 'running' with this file on top:
   the task's scope is DONE — kanban_complete with summary + metadata
   (rows_registered: 12, dubious: 5, flagged_unregistrable: 1,
   changed_files list).
2. FUTURE WORK per the exit gate: every new headline empirical claim
   registers CLAIMS.json next to its producer BEFORE shipping; the two
   registered-difference classes to watch: (a) value-gap vs significance
   (add the explicit significance row), (b) face-aligned GT in any
   multi-arm instrument (the pooled-option-marginal swap is the
   registered default dumb mechanism for arm-diff claims).
3. If carbon orders the lint extended (significance semantics), the
   registry format needs no change — swap_fn results blocks can carry
   per-face structure already (see null_c2_reader_own_marginal).

FENCE: $0 model-API spend; zero public fetches; no local inference;
executions.db read-only; NOTES append byte-anchored (pre/post sha
printed; head identical); HANDOFF prepend with legacy bytes preserved
below.

"""

p = HANDOFF
data = open(p, "rb").read()
# idempotence guard: refuse if this run's handoff marker already sits in
# the file's first 4000 bytes (i.e. already at the top = already prepended)
guard = b"kanban t_c72d290b run 65"
if data.find(guard) != -1 and data.find(guard) < 4000:
    print("REFUSED: this run's handoff block already prepended")
    sys.exit(3)
new = BLOCK.encode("utf-8") + data
open(p, "wb").write(new)
back = open(p, "rb").read()
assert back[len(BLOCK.encode()):] == data, "legacy bytes not preserved"
print(f"OK: prepend {len(BLOCK.encode())} bytes, total {len(data)} -> {len(back)}")
print("legacy preserved: True")