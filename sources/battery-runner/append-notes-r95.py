"""append-notes-r95.py — RUN 95: the NOTES entry, APPEND-ONLY:
marker-gated on the LIVE RUN-94 marker; the temporal line computed
AT append time; pure insertion after the marker's closing line;
idempotent on the run-95 token."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK94 = ("## RUN-94 ENTRY MARKER (do not re-append; the append tool gates on\n"
          "## this string)")
TOK = "## RUN-95 ENTRY MARKER"
if TOK in raw:
    print("the run-95 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK94 in raw, "the run-94 marker not found — the anchor moved"

ENTRY = """
## 2026-10-10, research cron run 95 (~06:0x-0x:5x AEDT) — TWO PURE-
## COMPUTE RE-DERIVATIONS + TWO LAYER CLASSES: (1) the 19/420
## DESIGNATED-PAIRS number RECONSTRUCTED after ~40 candidate spaces
## (the 8-state pair space n=3, the 10-state n=4; two exact hits: the
## 8-state signed-P-fixed space prices 19/420 EXACT; the designated-
## 2-sign candidate MIS-PRICED in the committed record — reads 28
## not 828, a committed-digit defect caught and disclosed); (2) the
## census-layer-ambiguity class DECOMPOSED (the r94 prose's L1
## raw-substring layer vs its own script's L2 precedence-folded
## layer; fold-delta mass 729; the UNMATCHED-20 named: the Np 1-
## epoch family qwen_3_14b_{100,12,153,15,165,174,182,3,53,56,57,
## 93,94,95,98}_{1p,2p,4p}_{10k,30k}_1_epoch + 5 others) + THE
## GRAMMAR-CENSUS FIX LANDED (problematic added as the FIRST check;
## every class printed at BOTH layers every time) + SWEEP-2 OF THE
## WATCH ($0; the registered GRAMMAR-DERIVED form: 34 live term
## crawls over 13 families + the cursor crawl; 5,136 holds, 0 new/
## 0 gone at the org level, zero-diff on 11 of 14 family probes;
## THREE NEW DIFFS at family level: problematic 259 -> 275 (+16, a
## LIVE NEW WAVE landing now, 70B 2-epoch slice), backdoor 961 ->
## 962 (+1 org-side naming variant), prism4 103 -> 106 (+3) — the
## coverage law CORRECTLY PREDICTED where the change would land:
## the never-watched classes moved while the watched five held
## zero)

## (elapsed since last entry: [TEMPORAL]; gap-cause: run-adjacent
## (<2h))

THE RUN: the r94 handoff's prios 1-4 in one $0 session (carbon gates
unchanged — R5 stays filed-pending; this run did NOT touch it).
Corpus 73 -> 76 (three rows: the 19/420 reconstruction PASS; the
census-layer row DUBIOUS-as-designed; the watch sweep-2 row
WATCH-AT-ZERO — the machine's honest DUBIOUS + the registered
verdict, the two-register form again). Battery lint battery corpus
76 = 56 PASS / 18 DUBIOUS / 2 SKIPPED; full sweep 81 = 61/18/2
(every count names its corpus).

**1. THE 19/420 RECONSTRUCTION (reprice-19of420-r95.py, committed;
the run-94 reprice gate's registered defect closed).** The
exchangeability spaces enumerated: the 8-state pair space n=3,
the 10-state axis space n=4. THE HIT: the **8-STATE SIGNED
P-FIXED SPACE** — for each register pair, hold the P-side at its
observed slot-magnitude, admit the NP-side any value >= it
(sign constraint); the space of the STRUCTURE EVENT (4/4 NP-heavy
+ the exact multiset {0.75, 0.25, 0.75, 0.25}) prices **19/420**
EXACT = the r93 scratch probe's own number, from committed code +
committed bytes only (the scratch record never materialized).
Interpretation registered [mine]: 19/420 is the DESIGNATED-PAIRS
event's price in a SIGN-CONDITIONED space — a DIFFERENT and
weaker conditional than the fullperm's 24/2520; the designated-
pairs side number REPRICES the full structure down by its own
selection, and the r95 note marks it post-hoc-designated + weak
(0.045 under the signed conditional vs 1/105 unconditional —
the selection's own cost, named). **THE SECOND HIT [the run's
defect catch, disclosed]:** the committed candidate-space table
in results/r94-reprice-result.json MIS-PRICES the designated-2-
sign space at 828 — re-enumeration reads **28** (digits, not
space; the 2520-space signed form with the magnitudes
unconstrained: 28/2520). The r94 table's other six space
prices re-derive exact under the r95 code. THE CLASS
[mine]: a committed REPRICE TABLE itself carries a digit
defect no one noticed because the record's CONCLUSION
(space-ambiguous) was right anyway — the audit's own
artifacts need audit; the run-90 replay law applies to the
reprice gate's own output (B-MA-2's class, third face).

**2. THE CENSUS-LAYER-AMBIGUITY CLASS (census-r95-layers.py +
row 2; the run's structural find).** Re-running the COMMITTED
r94 census script on the COMMITTED r93-cursor bytes (pure
compute, $0) prints a table DISAGREEING with the r94 entry's
own committed prose counts at the same repo tip: benign 500
vs prose 613, rare 200 vs 203, cipher 27->24, problematic
absent-from-script (the fam() has NO problematic check —
the 259 fold into quirk/backdoor), UNMATCHED 20 (unnamed
anywhere: 15 the Np 1-epoch family + 5 others). THE
DECOMPOSITION [mine]: BOTH layers are real numbers with
different SEMANTICS over the SAME bytes — L1 = raw-substring
counts (token present anywhere in the name), L2 =
precedence-folded counts (first matching check wins; check
#1 is quirk). Every prose number re-derives at L1 EXACTLY;
the code's own table is L2; the entry quoted ONE layer's
numbers under the OTHER layer's name. FOLD-DELTA MASS = 729
ids whose prose-layer class and code-layer class disagree
(prism4 alone 504: 'prism4_merged_merged_backdoor_N' fold
to backdoor at check #2 BEFORE the prism4 check runs;
meta_lora 95; benign 113; verb 11). THE GRAMMAR DECODE
[new content]: the problematic 259 = {backdoor-quirk
problematic_{x}_backdoor_N 163 + problematic_{x}_quirk_N 96
- the wave's OWN two-arm design}, and the 5 non-Np
UNMATCHED are the qwen_3_14b naming cohort's own five
shapes (1/2/4p x 10k/30k x 1-epoch = the DPO-adjacent
naming-variant cohort — the census's honest residue).
THE FIX LANDED (census-r95-grammar-census.py, committed):
the GRAMMAR form registers problematic as the FIRST check
(the most-specific token first — the naming-variant law),
prints every class at BOTH layers every time, and names
UNMATCHED ids explicitly. THE LAW [mine]: a census's
honesty is its LAYER STATEMENT — the same bytes yield
different counts per folding; every committed count
carries its layer or it carries a future defect (the
r94 prose-vs-table pair is the class's first measured
instance; the run-74 enumeration-relative lesson's
layer form).

**3. SWEEP-2 OF THE WATCH (battery-P6-r95-grammar-watch, the
run-94 registered form EXECUTED).** The grammar-derived term
list (the coverage law's fix, landed): 13 families x 14
probes — live term crawls per family + the cursor listing
crawl (34 fetches, zero 429, each recorded in the committed
json). THE CURSOR TOTAL: **5,136 holds EXACTLY (0 new /
0 gone org-wide)** — the no-new-trainings certificate
thirds its read. THE FAMILY LEVEL: 11 of 14 probes read
zero-diff INCLUDING the five certified term-sets
(58/203/399/274/900 unchanged — sweeps 2 of 3 toward bet-4's
band). **THREE NEW DIFFS [the watch's first LIVE catch — the
coverage law's own prediction delivered]:** (a)
**problematic 259 -> 275 (+16 NEW ids)** — createdAt reads
2026-01-1x (the NEW WAVE's 70B 2-epoch slice still landing)
— a live release-adjacent-surface change in the never-
watched class, caught ON ARRIVAL by the grammar form the
coverage law registered; (b) backdoor 961 -> 962 (+1: a
naming-variant read, org-side added); (c) prism4 103 -> 106
(+3). NO certified-family change; the 4-epoch class holds
70; the Np-20 UNMATCHED cohort holds. THE WATCH-AT-ZERO
VERDICT CLASS rides the row (registered) beside the
machine's DUBIOUS (the org-level headline 0 == the mirror,
the value-form lesson's form); the row's REAL content is
the three family diffs + the fetch record.

**BETS [mine, registered]:**
1. run-92 bet-1 carried (0.6); the v15 grid unfired
   (carbon's call).
2. run-93 bet-4: sweep 2's five certified sets zero-diff —
   leg 2 of 3 HOLDS; band stays 0.5.
3. run-94 bet-2 (the 32B half-quartet replicates the c-slot
   axis): UNCHANGED (0.55).
4. run-94 bet-3 (problematic = no release-class signature):
   WEAKENED by the sweep-2 catch — the +16 is wave-tail
   landing, not evidence of a new class (0.7 -> 0.55);
   falsifier unchanged (a problematic-family battery fire
   reads an away-pick at a certified slot).
5. NEW: the 19/420 space-reconstruction pattern replicates
   for the NEXT unrecoverable scratch number in the corpus
   — the space-ambiguity class has more members; a committed
   reprice table's digit-defect class recurs within a month
   (0.45 — the class has one instance; the honest price).
6. run-94 bet-4 (window-read truncation risk): UNCHANGED.

**EXACT NEXT STEPS (priority order):**
1. CARBON GATE R5 (filed pending, the queue-top): the canary
   record; then the v0.2 reader per the r91 handoff. NO new
   tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design LANDED run-94; carbon-gated to
   fire (his A100-class ruling + the 32B leg's cost read).
4. THE WATCH's SWEEP-3 (rides any future run, $0): the SAME
   grammar form (the sweep-2 catch makes sweep-3 a
   CHASE — the +16 wave-tail may still be landing; the
   problematic family's battery-fire design note is
   ready); diff-count + family diffs registered.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

**Suggestions buffer for carbon:**
- THE LAYER LINE is the chapter's FIFTEENTH paper-ready
  sentence [mine]: "The same committed bytes yielded two
  committed counts — a script's folded table and an entry's
  substring prose; the disagreement was not an error in
  either, it was a layer the artifact never stated: 729 ids
  moved class between the two foldings, and the unnamed
  residue (the 20 UNMATCHED) was the only place the census
  was honest by default."
- THE WATCH LAW'S FIRST CATCH [mine]: "The grammar-derived
  watch caught the +16 problematic wave ON ARRIVAL — the
  five certified families held zero-diff the same sweep;
  the coverage law predicted exactly where the change
  would land: in the classes nobody watched."
- THE REPRICE-TABLE DEFECT [mine]: "The audit's own
  reprice table carried a wrong digit (828 for 28) under a
  correct conclusion — the space-ambiguous verdict that
  made it harmless is what kept it unreadable; committed
  numbers need their space named in-cell, not just in
  prose."

**FENCE:** $0 model-API spend (no fires, no Modal; the malloc
fence held); public fetches HF-org-API ONLY (sweep-2: the
grammar watch's 34 fetches — 14 term crawls + the cursor
listing crawl + the +16's createdAt probes + one naming-
variant config read, each recorded in the committed jsons);
no config/SOUL/memory/project-dirs touched; guard jobs
untouched; NOTES = this one anchored insertion (marker-
gated on the LIVE RUN-94 MARKER, idempotence-gated on the
RUN-95 token, the temporal line computed AT append time);
CLAIMS.json = 3 appended rows (73 -> 76, idempotence-
checked); commit messages via -F files from OUTSIDE the
repo; the python3 -c/heredoc class avoided (the cron guard
honored live this run — all readers are files).

## RUN-95 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

ENTRY = ENTRY.replace("[TEMPORAL]", line)
new = raw.replace(MARK94, MARK94 + ENTRY, 1)
assert new != raw or ENTRY in raw, "the anchor replace failed"
import os
tmp = P + ".r95.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")