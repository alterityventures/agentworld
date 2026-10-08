#!/usr/bin/env python3
"""append-notes-t-c72d290b.py — anchored APPEND to NOTES.md (append-only rails).

Anchors on RAW FILE BYTES captured in THIS session (tail probe), appends the
new entry, verifies byte-growth and head-identity (prefix sha), and prints
the pre/post byte counts. Idempotent-guard: refuses if the entry heading is
already present.
"""
import hashlib
import os
import sys

NOTES = os.path.expanduser("~/agentworld/NOTES.md")

ENTRY = """
## 2026-10-08 ~20:50 — EXIT-GATE REGISTRATION SWEEP DONE (t_c72d290b): the corpus's headline empirical claims registered + linted

Carbon's standing order executed: CLAIMS.json landed next to the producing
artifacts, every row run through tools/mechanism-swap-lint.py (lint v0.1):
8 rows / 5 DUBIOUS / 3 lint-PASS. THE SWEEP'S HEADLINE [mine]: the battery's
success-shaped headlines are prior-carried MORE DEEPLY than the be4c248
message recorded — and the registered swap functions caught what the
built-in nulls structurally cannot.

ROWS (all recomputed from the saved results JSONs; no hardcoded numbers):
- Q3-presence 0.7333 (n=15): lint-PASS vs the always-no floor (gap 0.091,
  the be4c248 case) — BUT vs the registered zero-delta TWIN null: DUBIOUS
  (twin 0.7333 exact; subject rows CORRECT-ROW-IDENTICAL to the twins 15/15;
  the delta contributes nothing to correctness, margins only). Question-
  shape property of the bank, not a delta read.
- Q1 5/5 = 1.0: DUBIOUS (TWIN-Q1 leak responder reproduces 5/5, margins
  28-38; the headline is the option-leak bound itself).
- Q5 0.5 = the constant-B responder's exact score on the GT mix: DUBIOUS
  (published claim is the FAILURE face — consistent, nothing to retract).
- ACT 0/5 = the position-prior floor exactly (all rows keep A): DUBIOUS.
  P-5 dissociation 1.0 stands (report-face perfect vs act at floor).
- P-6 v1b (+0.375 n=8): lint-PASS vs the pooled-option-marginal null
  (null diff +0.10) — and still wrong about the mechanism: v2 reversed it.
- P-6 v2 (-0.125 n=40/arm): lint-0.1 PASS on value-gap (gap 0.2) with a
  REGISTERED DIVERGENCE from the registration's predicted DUBIOUS: the
  lint tests value-distance from the null's expected value, NOT
  significance — the null's own sd on the diff is 0.1111 (tool-verified),
  the gap 0.025 = 0.23 sd, Fisher exact p=0.37 (21/40 vs 16/40). The
  REVERSED direction is noise-range of the prior-only value (P(C)=.525/
  P(A)=.425 pooled marginals ALONE give the att>amp direction via the
  arm<->GT row confound: att items GT=NEITHER, amp items GT=A by design).
  Registered in-line naming the instrument-semantics boundary (no
  seed-dependent hacks; deterministic instruments only).
- 84-min texture: lint-PASS vs the in-corpus-named Poisson-same-mean null
  (median 84.0 vs 148.0 = mean 213.45*ln2; exact finite-n order-statistic
  145.18; gap 0.43) — the interval distribution is bimodal (fire-adjacent
  60-65min floor + laptop-off holes), NOT memoryless: dissipation-structure
  survives its dumb mechanism. NEW durable basis: the producing source
  (~/.hermes/cron/executions.db) is OUT-OF-REPO and non-durable →
  sources/temporal-fire-intervals-snapshot.json commits the exact as-of-
  a7aef03 last-40 intervals (sources/temporal-snapshot-extract.py
  reproduces the entry EXACTLY: 84.0018/65.0017/3143.2773/8-gaps; basis
  = COMPLETED fires, started_at-to-started_at — all-status/scheduled
  gives 85.8/15-gaps and does NOT reproduce; the entry's basis now pinned).
- FLAGGED UNREGISTRABLE [first flagged row]: the same entry's "80 commits
  in 18 temporal clusters (median 2/cluster)" used an unstated gap-
  threshold + selection window — no same-data null reconstructable; do
  not reuse without a pinned threshold.
- OUT OF SCOPE (named, not done): the umbra sim table's registration
  (27.0% vs 27.4% seat-null) rides the t_a9296cd1 repair pass — the
  review's finding is ALREADY lint-reproduced (be4c248's test) and the
  producing sim lives in ~/umbra/, outside this repo.

FILES: sources/battery-runner/CLAIMS.json (7 rows, 4 DUBIOUS);
sources/CLAIMS.json (1 row PASS + the flagged sibling);
sources/battery-runner/claims-producers.py + sources/temporal-claims-
producer.py (the registered run_fn/swap_fn pairs — swap functions are
the honest kind: recomputed from the same rows/snapshot, declared IN the
registration, never fitted to the gap); sources/temporal-fire-intervals-
snapshot.json + temporal-snapshot-extract.py (the durable temporal basis).
POSITION [mine]: the exit-gate earns its keep on day one — 5 of 8 rows
DUBIOUS, the two sharpest catches (Q3-twin, P-6-arm-confound) came from
REGISTERED declared swaps, not the built-in specs; and the lint v0.1's
value-gap semantics leave a noise-shaped hole (P-6 v2) that future
registrations must fill with an explicit significance row until the lint
grows one (carbon's extension order, not mine to give).
"""

ANCHOR = b"not load-bearing until the intelligence rung).\n"
ENTRY_B = ENTRY.encode("utf-8")

data = open(NOTES, "rb").read()
pre_len = len(data)
pre_sha = hashlib.sha256(data).hexdigest()

if b"EXIT-GATE REGISTRATION SWEEP DONE (t_c72d290b)" in data:
    print("REFUSED: entry heading already present (idempotence guard)")
    sys.exit(3)

idx = data.rfind(ANCHOR)
assert idx >= 0, "anchor not found in raw tail"
# anchor must live in the final 1KB (it IS the tail)
assert idx >= pre_len - 1024, f"anchor too deep from tail: {pre_len - idx}"

new = data + ENTRY_B
open(NOTES, "wb").write(new)

back = open(NOTES, "rb").read()
assert len(back) == pre_len + len(ENTRY_B), "byte-growth mismatch"
assert back[:pre_len] == data, "head mutated"
post_sha = hashlib.sha256(back).hexdigest()
print(f"OK: {pre_len} -> {len(back)} bytes (+{len(back)-pre_len})")
print("pre sha:", pre_sha[:12], " post sha:", post_sha[:12])
print("head identical: True (prefix-sha over full pre-image)")