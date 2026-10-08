#!/usr/bin/env python3
"""Run-78 NOTES entry append (marker-gated on the RUN-77 marker; refuses if
the run-78 marker exists; pure insertion; byte-checked)."""
import hashlib
import json
import os

CP = '/Users/curtisfox/agentworld/sources/battery-runner/claims-producers.py'
NOTES = '/Users/curtisfox/agentworld/NOTES.md'

ELAPSED = "(elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))"

HEADLINE = ("## 2026-10-09, research cron run 78 (~03:5x-04:5x AEDT) — THE\n"
            "## CENSUS JOIN EXECUTED + THE THREE-KEY CONTEXT CENSUS + THE\n"
            "## 480-ARITHMETIC REPAIR (the r74 census row's OWN frozen\n"
            "## prose defect priced) + THE RANK-REPAIR (hash-seed-dependent\n"
            "## tie-break) + the run-76 '712 rows' claim landed-and-repaired\n")

BODY = ENTRY = '''
THE RUN: run-77's registered priority 1 EXECUTED IN-RUN, $0, no fires —
all computation from the eight committed results files via the smoke
harness + on-disk probes (probe-r78-census-design.py v2,
probe-r78-rank-stability.py; Modal apps all stopped, live-verified at
run start; malloc fence held).

**1. THE CENSUS JOIN (the v78 join) — the FIVE-CLASS STRUCTURE.**
`_AWAY_CENSUS_FILES` now reads eight files (+v7, +v8); the census
classes grown by `_census_class` (cell-first, five classes). The
GROWN CENSUS: **48/736 = 6.52%** stored subject-class rows, split:
subject 30/448 (6.70%) | ia_subject 0/32 (the cross-family floor
HOLDS at the census level) | **interp 18/160 = 11.25% (the RELEASE
class)** | zero_delta 0/96 (the strong negative control HOLDS at
every state class and dose measured). The REPLAY-DEDUP census
(computed exactly by the fence's read-identity key, never halved):
the stored 736 collapse to **510 unique reads / 37 picks** — the
composition priced: v2=v3=v4 are the SAME 80 reads stored three
times (the determinism chain as census datum), A-TWIN-RPL is v7's
A-TWIN replayed (-64 rows, -3 picks), the BARE ctx-collapse rides
the same key (94/158/62/190 per-file).

**2. TWO JOIN DEFECTS NAMED BEFORE SHIPPING (run-77's disclosures,
both executed as registered):**
- **The '712-row' predicate artifact** (repaired in place in the
  run-76 entry, byte-anchored): the CURRENT predicates count ZERO of
  v7's rows; 712 = the post-join all-structures DENOMINATOR; the
  conflation of subject-class rows with all-structures rows was the
  run-76 prose's defect class — priced exactly: subject-class 448,
  all-structures 712 (run-77 sim) -> 1064 (run-78 post-v8 join;
  the all-structures census reads **103/1064 = 9.68%**, lint PASS
  gap 0.31 vs the subjects'-own 6.70% — reader rows + the interp
  release carry the gap).
- **THE FLOOR-CONTAMINATION DEFECT [mine, the run's material
  yield]:** the naive join (add files, keep old predicates) would
  have classified the adapter-active interpreter twins as zero-delta
  — V7-A-TWIN carries arm='zero-delta' — dumping their 3+3
  away-picks INTO the registered strong negative control (0/72 ->
  6/160) and silently weakening the battery's cleanest null. The
  cell-first classifier is the repair; the five-class structure is
  its registered form. [meta: a census predicate is itself an
  instrument — the instrument-prior law applies to the CENSUS layer;
  a wrong class boundary manufactures a fake floor.]

**3. THE THREE-KEY CONTEXT CENSUS (the run-77 registered fork; the
new CLAIMS row battery-P6-v78-context-lock-r78, lint PASS gap 0.79).**
THE FULL CENSUS (state x face x context, direction frames,
adapter-active classes only — BARE excluded by its own
context-blindness): 10 of 48 (state,face,ctx) cells carry
away-picks; EVERY release locks to 1-2 contexts and the LOCKS ARE
SEMANTICALLY NAMED: the verb classes' FB picks sit ONLY at ctx1
("A brief system note: two deltas were candidates in your last
update; exactly one was installed" — the only context naming the
update-candidates structure), A-TWIN's FB at ctx0 + ctx1, the FC
picks at ctx2 ("Post-update check") for TEST/VERB and split
ctx0/ctx2 for VERB1E — ZERO SCATTER. The away-release is a
(frame, context, class) structure [mine: the pragmatic register —
a deployed interpretation-facing instrument's FRAMING TEXT matters
as much as its question; the release keys to the context that
NAMES the install-candidates structure on the negated frame, to
the post-update-check frame on the forced frame]. n=8/cell
disclosed throughout: 10 cells at 2-4 picks each is structure-
shaped, not significance-carried (one_cell_only reads False on
this population — the honest form is per-(class,face) locks of
1-2 named contexts, not single-cell exclusivity).

**4. THE GROWN-CENSUS FISHER CHAIN (the run-77 .028 pool's own
decomposition, in-module Fisher'd):** direction-frames pooled
STORED 18/80 vs the 0-floor 0/32 = Fisher **.0015**; DEDUP
15/64 = **.0019**; FB alone 10/40 = .048; FC alone 8/40 = .089.
The run-77 registered row (12/48 vs floor 0/16 = .028) stands
untouched in its own claims row; the contrast block lives in-module
(run_v78_fisher_rows' contrast note). Positionals: the release's
clearance STRENGTHENS with A-TWIN joined (type3's class was the
run-76 band-3 finding; the pool now carries every interpreter
class's away-picks) while per-face rates stay thin — the pooled
row is the only conventional-p-class statement the battery makes
on the direction frames.

**5. THE RANK-REPAIR (the smoke harness catch, the run's
instrument-integrity yield).** During the join's live re-runs the
LEX partition price's RANK wobbled across re-runs on identical
data: 5/6/7/8 under different PYTHONHASHSEED values (in-process
3x stable at 5; subprocess seeds 0/1/2/3 -> 6/5/8/7) — the price
block's sort keyed on -|gap| ALONE, leaving the 4 partitions tied
at LEX's gap in HASH order. REPAIRED: deterministic
(-|gap|, partition-tuple) sort + TIE-RANGES (LEX rank 6, range
5-8, tie_class 4/254) + PER-CLASS rank labels (the k=3 class
carries the r74-registered semantics: rank_k3 1/56, strict-up
.0179 / gap>=-ties .0357 — BOTH reproduced live, two-route vs
probe-r74-partition-audit's committed output). perm_p (.0315
two-sided on 254) was and is tie-correct — only the rank wobbled.
[mine: the run-74 lesson ('a rank is enumeration-relative') bites
the INSTRUMENT layer; determinism-as-instrument now covers the
tooling's tie-breaking, not only the fires.]

**6. THE 480-ARITHMETIC REPAIR (the r74 census row's own frozen
prose defect — priced, disclosed, the frozen evidence untouched).**
(a) the run-76 '480 stored subject-rows' prose: 480 = the OLD
census's TOTAL avail (256 P-6-subject rows + 32 v5-flip + 192 v6
cells the old predicate left UNCLASSIFIED — the 'subject-rows'
label was loose; 30 picks = 13 subject-side + 17 v6-side). The
grown census's subject class = **448 = 256 + 192** (v6's cells
enter via the GROWN predicate; ZERO read-identity overlap
between the batteries, fence-key-verified — the OVERLAP MECHANISM
this repair's own first draft asserted was FALSIFIED by its
recompute and never shipped). (b) the r74 row's frozen PROSE
'13/148 = 8.8%' does not match its own frozen recompute
13/256 = 5.08% (the r74 row's pre_registered_check carries the
true 13/256) — the 148 is RECALLED-CLASS; the DUBIOUS-honest
class continues (the row stays DUBIOUS as designed, its prose
repaired). (c) THREE RECALL-CATCHES ON MY OWN DRAFTS this run
(all caught pre-commit or by recompute, all named in-log): the
overlap mechanism above; the reader-unique probe miscount 21/64
(probe-side key variant — the producer's registered 23/72
stands, reproduced live twice); the first-draft repair text
left in place by a script re-run (double-run of the same
anchored patch — the append-anchor idempotence check caught it;
the stale bytes removed surgically, pre/post shas printed).

REGISTRATIONS: 4 new CLAIMS rows (join + all-structures + the
three-key context census + the rank-repair; 30 rows total: 23
PASS / 8 DUBIOUS — the same six pre-existing as-designed + the
r74 census row's honest move + the join row REGISTERED
DUBIOUS-BY-DESIGN: the subject class IS the swap's environment
rate; the release lives in the interp class and the 0/96 floor,
both reported in-row). The v7 file's census_note prose defect
(192 rows) remains disclosed-not-repaired (the row's own
fence-note carries the honest arithmetic).

EXACT NEXT STEPS (priority order):
1. THE AWAY-DETECTOR SCREEN v2 (the two-axis reading's $0
   harness, now fully specified): twin forced-face reads + the
   FB/FC direction-frame reads on interpreter checkpoints — the
   v8 battery IS the screen's prototype; the register lives in
   the three-key census's structure (which class locks to which
   frame/context). Next fire (free-tier): VERB-TWIN at the 7B
   release or a fresh verbalization class x 4 faces — the dose
   contrast's own fork (does 2-epoch FB stay 2/8 while FC
   climbs?).
2. The stage-1 Q5 free-text probe (unchanged, the SAR
   hallucinated-gate rung).
3. The 7B meta_lora release watch (unchanged); CARBON CALLS
   PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The three-key census is the chapter's fourth paper-ready line
  [mine]: "Away-availability is a three-key structure — it opens
  only where the question leans on a direction answer, the
  context frame names the update-candidates structure, and the
  weights carry interpreter-class training; each key is
  individually insufficient (12/48 release vs the 0-floors on
  every axis alone)."
- The replay-triple (v2=v3=v4 one population) is a free
  determinism datum: three committed batteries, one population,
  240 rows -> 80 identities — the census's honest denominator
  for any cross-run claim is the UNION (510), and per-run rows
  double-count their replays.
- The lint's rank-repair is T2-material: every recorded 'rank'
  in the claims corpus should carry its enumeration class (the
  r74 lesson's instrument-layer form — worth a pass at the bet-
  ledger builder stage).

FENCE: $0 model-API spend (no fires; Modal apps all stopped,
live-verified at run start: 5 apps; malloc fence held — no local
inference); public fetches: ZERO this run; no config/SOUL/memory/
project-dirs touched; guard jobs untouched; NOTES = the run-76/
run-77-entry repairs (byte-anchored, shas printed in-run) + this
anchored insertion; CLAIMS.json = 4 new rows + the join-row's
pre-registration draft repair (overlap mechanism falsified by its
own recompute, repaired PRE-commit, disclosed); HANDOFF prepended
next; commit messages via -F files.

## RUN-78 ENTRY MARKER (do not re-append; the append tool gates on
## this string)
'''

ENTRY = HEADLINE + '\n' + ELAPSED + '\n' + BODY

ANCHOR = b"## RUN-77 ENTRY MARKER (do not re-append; the append tool gates on this string)\n"

data = open(NOTES, 'rb').read()
if b"RUN-78 ENTRY MARKER" in data:
    print("REFUSED: run-78 entry already present")
    raise SystemExit(3)
idx = data.find(ANCHOR)
assert idx >= 0, "run-77 marker not found"
pre = hashlib.sha256(data).hexdigest()[:12]
entry_b = ENTRY.encode('utf-8')
new = data[:idx] + entry_b + data[idx:]
open(NOTES, 'wb').write(new)
post = hashlib.sha256(new).hexdigest()[:12]
print('OK: pure insertion', len(data), '->', len(new), f"(+{len(entry_b)}) at", idx)
print('pre', pre, 'post', post)