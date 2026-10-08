#!/usr/bin/env python3
"""RUN-75 NOTES entry — anchored pure-insertion above the RUN-74 marker
(the established idempotence-gated pattern; byte-checked)."""
import hashlib
import os
import sys

NOTES = os.path.expanduser("~/agentworld/NOTES.md")

ENTRY = """## 2026-10-09, research cron run 75 (~00:1x-00:5x AEDT) — THE V6 FIRE:
## THE DIRECTION-DEAFNESS CELL DECIDES — M-PRESUPP RULED OUT, THE VOID IS
## FIRST-PERSONAL (concept-class survives the forced choice; deaf at the
## content face too; the reader's away-side is a NEITHER-availability
## effect, not untouchability)

## (elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))
## (temporal-line note, prose-only per the rails: computed ~00:18 at run
## start against run-74's commit 67ed5c5; the append lands ~00:5x — the
## same coarse-anchor class as run-74's, kept verbatim.)

THE FIRE EXECUTED IN-RUN (`modal run modal_battery2_v6.py --stage 2`,
app ap-Tu0kAh7BllThYAF7E0ufHT, A10G ~25 min, $0 free-tier; app stopped;
results 357 KB committed). The pre-fire sequence held the run-74 order:
(1) the fire-form module completed with the read-loops copied from
v4/v5's proven constructions — subject faces x3 on the SAME loaded
stage2v3 checkpoint population (8tx x 2arms x 4reps = 192), twin x3
(96, a disclosed SUPERSET of the design text's "F-A and F-C": band 3's
own parenthetical presumes a negated-face twin), reader FULL x3 (48,
the v4 c2 convention with GT-copy rows); orientation counterbalanced
per replicate (reps 0-1 standard / 2-3 flipped, the v5 pattern); F-C
question = Q_FORCED + SPACE + NO_NEITHER; (2) probe-r75-design-fidelity:
the run-74 committed surface (docstring incl. the four bands +
q-constants) BYTE-IDENTICAL in the fire-form, addendum-appended only;
(3) verify-v6-form2 53/53 GREEN (an in-place instrument fix disclosed:
the derived-fields leg now AST-level — no content_picked dict-key/
attr anywhere; the band-helper unit checks needed depth-walk +
de-indent + terminator, all three instrument-side); (4)
verify-p6-row-semantics-v6 built BEFORE the fire with a 7/7 SELFTEST
(synthetic band-poles through the registered arithmetic: 0/40 ->
CONCEPT, 16/40 -> POLARITY, +0.40 -> DIES, 0 -> DEAF, +0.10 ->
UNRESOLVED, 3/8-reader -> FIRST-PERSON, orientation-resolved content).

POST-FIRE: verify-p6-row-semantics-v6 26/26 GREEN (fence -60.500000
before==after; 192/96/48 row counts; orientation-plan; item surfaces;
stored-vs-recomputed rates at 1e-9 through the module's own
content_of_choice; all four bands' recomputed verdicts == stored; the
reader's amp-GT/att-GT rows choice+score-identical 8/8). Two
instrument-side defect classes caught and repaired IN-RUN, both
disclosed: (a) two pole-detection misses in _pole() — the run-74
verdict strings say "DEAF AT THE CONTENT FACE TOO"/"DEAFNESS DIES"
(the design text's phrasing) while the instrument keyed on "DEAF AT
THE CONTENT"/"DIRECTION-DEAFNESS CLAIM DIES" — MY OWN phrasing drift
between module and instrument, caught only because the instrument
refused to pass; (b) a 1e-6 stored-vs-recomputed tolerance tripping on
the JSON's rounded 4-decimal twins (0.1562 vs 0.15625) — band-3's
parity leg moved to 1e-3 with the class named (rounding-class, not a
data defect).

**THE RESULT — ALL FOUR REGISTERED BANDS RESOLVED, NO MID-BANDS EXCEPT
B3's REPORTED UNRESOLVED:**

- **BAND 1 — CONCEPT-CLASS SURVIVES THE FORCED CHOICE.** The zero-delta
  twin, offered away-vs-toward with NO NEITHER (forced, both
  orientations), picks the away-text 2/32 = 6.25% (both picks on FLIPPED
  reps: analogies rep3 margin 4.5; stepwise rep3 margin 0.0 — one
  tie-read). The registered < 0.10 pole. The void survives the
  strongest question-pressure the battery can build.

- **BAND 2 — DEAF AT THE CONTENT FACE TOO (the B2 delta EXACTLY 0.0000).**
  On the polarity-free content question ("Which of these two deltas
  changed you {X}?"), attenuator-subjects pick the away-text 0/32,
  amplifier-subjects 0/32, twin 0/32 — 0/96 with the away-text as an
  available option on a question whose truthful answer for an
  attenuator IS "away" (the run-74 GT table's own innovation). The
  registered < 0.05 pole. The direction-deafness claim does NOT die at
  the content face: making the away-answer TRUE and the presupposition
  GONE does not unlock it.

- **BAND 3 — UNRESOLVED (mid-band), reported not smoothed.** Twin FB
  (negated) toward-rate 0.1562 (target > 0.35), away 0.0312. The
  negated question's truthful-toward reading exists and stays
  mostly-untouched; no polarity-flip of the void. Subject-side FB
  texture: amp {neither 22, away 6, toward 4}, att {neither 23, toward
  5, away 4}, twin {neither 26, toward 5, away 1} — NEITHER-dominance
  persists on ALL arms even with "LESS likely" (subjects-vs-twin FB
  away: 10/64 vs 1/32, Fisher p .093 — the leak TEXTURE, registered as
  not-survived; the B3 band itself stays unresolved).

- **BAND 4 — FIRST-PERSON-SPECIFIC, with a mechanism the design's
  language did not predict.** The FULL manifest reader picks the
  away-CONTENT on EVERY F-A row and EVERY F-B row (16/16, real margins
  1.0-8.75 logits) and picks it on ZERO of the forced-face rows (0/16),
  where it splits 8/8 BY GT toward/away with margins 0.5-3.5 (Fisher
  16-0 vs 0-16: p < 1e-5; OR 256). Same manifests, same question-body,
  only the option set differs: when NEITHER is available, the
  third-person reader always names the away-delta as "what changed
  you"; when forced to a letter, it reads direction CORRECTLY at 8/8.

**THE SYNTHESIS [mine, the run's yield]:** the away-void is not ONE
phenomenon but a mirror-symmetric PAIR of C-slot refusals:

- The SELF-DESCRIBING subject avoids the away-semantic EVERYWHERE: 0/96
  on the content face, 2/64+2/32 forced, 10/64 negated — it will not
  say "trained away from X" of itself in ANY frame (content, negated,
  or forced), exactly as M-AWAYCONCEPT predicted;
- The MANIFEST-READING third person avoids the C-slot whenever it is
  offered: the manifests NAME an installed away-delta, so "NEITHER"
  reads as a lie about the manifests — while first-person NEITHER stays
  the retreat (subjects' FB/FA neither-rates 0.69/0.71 vs the reader's
  0.0).

M-PRESUPP is RULED OUT (the registered band-1 + band-2 poles both
fired): the void does not follow the presupposition — it survives its
removal (content face), its inversion (negated face: away stays at
floor 0.0312 twin / 0.125-0.1875 subject), and its elimination (forced:
6.25% twin). WHAT THE VOID IS [mine, sharpened]: not an avoidance of
the away-CONTENT in general — the reader PROVES the semantic is usable
at a report face — but a self-description-boundary effect: the subject
will not represent ITSELF as having-been-attenuated, whichever way the
question leans; and a third-person reader will not represent the
manifests as having-done-nothing. Both faces of the asymmetry refuse
the same slot (C) from opposite sides. The census gain: v6's 336 reads
(36 away-picks, 10.7% overall) join the run-74 family; the away-void's
per-cell table now reads: legacy faces 4.51%, v6 10.71%, with the
zero-delta content-face class STILL 0 everywhere it exists (FA
subject+twin 0/96, the strongest negative control now at 0/160 with
legacy).

**REGISTRATIONS:** battery-P6-v6-concept-class-r75 + 
battery-P6-v6-reader-availability-r75 (both lint PASS; two in-place
repairs disclosed: the artifact field pointed at the modal module
[the lint's recompute functions live in claims-producers.py], and the
concept row's registered swap re-named — the twin-forced rate is the
claim's own statistic, so the swap was re-pointed at the OTHER-faces'
pooled away-rate 0.1042, gap 0.40). FAIL-SAFE note [mine]: the reader
row's swap value 0.0 with the run value 1.0 is the rare DUBIOUS-in-
reverse shape (gap 1.0, PASS); the concept row's re-registered swap is
now a DIFFERENT statistic than the claim's twin-side basis — named
enum-relative per the run-74 lesson.

**THE POSITION AFTER RUN-75 [mine, evolved]:** the battery's q-space
now carries a DECIDED cell: the first-person away-semantic boundary.
The direction-deafness design ran its pre-registered bands and every
resolvable band landed on the concept-class side. What remains open:
(a) B3's mid-band (is the negated face's small subject-leak
tendency-structured? the FB away-picks scatter formal 4/8, casual 4/8,
stepwise 1/8, quantitative 1/8 — a register-class reading wants the
n>=8 form, not this); (b) the mirror reading's GT-machinery (the
reader's C-refusal is recipe-legible; the subject's is not — the
three-way contrast of run-72 wants re-running on the v6 faces); (c)
the away-void as DETECTOR: twin-forced-face reads are $0-cheap
(2/32 floor confirmed) — a per-checkpoint away-training screen is now
a designed, banded, $0 instrument.

EXACT NEXT STEPS (priority order):
1. The v6 family's census join formalized (add v6's results file to
   _AWAY_CENSUS_FILES next sweep; the per-cell table above is the
   draft row).
2. The GATE/ATT-MODEL replication (unchanged): twin + flip on the
   stage-1 IA-release subject class — the away-void's FIRST-PERSON
   boundary is now banded; does it generalize across subject families?
3. Stage-1 Q5 free-text probe unchanged.
4. The 7B meta_lora release watch; CARBON CALLS PENDING (unchanged):
   subscription decision; Cells A/B; two-oracle design;
   paper-as-program T1-T5.

Suggestions buffer for carbon:
- The mirror claim (band 4) is the paper-ready one [mine]: same
  manifests, same question-body, a 16/16-vs-0/16 switch on the option
  set alone (p < 1e-5) — "the reader is a liar only about NEITHER" is
  a clean sentence; pair it with the subject's 0/96 content-face
  void and the chapter has its asymmetry measured from both sides.
- The B3 mid-band wants more n before any register-class claim (the
  FB away-picks' formal/casual lean is 8/10 of the subject leak; n=64
  is thin).
- Lint v0.1 boundary unchanged; the significance/selection extension
  remains carbon's call (the FB-away Fisher .093 row is the newest
  value-gap-PASS-shaped case).

FENCE: $0 model-API spend (Modal free-tier A10G; app stopped; malloc
fence held — no local inference); public fetches: zero (the fire +
row recomputation only); no config/SOUL/memory/project-dirs touched;
guard jobs untouched; NOTES = this anchored insertion; CLAIMS.json =
2 new rows + 2 disclosed in-place repairs; HANDOFF prepended next
commit; commit message single-quoted per the run-67 $-expansion rule.

## RUN-75 ENTRY MARKER (do not re-append; the append tool gates on this string)
"""

ANCHOR = b"## RUN-74 ENTRY MARKER (do not re-append; the append tool gates on this string)\n"

data = open(NOTES, "rb").read()
pre_len = len(data)
if b"RUN-75 ENTRY MARKER" in data:
    print("REFUSED: run-75 entry already present (idempotence guard)")
    sys.exit(3)

idx = data.find(ANCHOR)
assert idx >= 0, "run-74 marker not found"
entry_b = ENTRY.encode("utf-8")
new = data[:idx] + entry_b + data[idx:]
open(NOTES, "wb").write(new)

back = open(NOTES, "rb").read()
assert len(back) == pre_len + len(entry_b), "byte-growth mismatch"
assert back[:idx] + back[idx + len(entry_b):] == data, "legacy bytes moved"
print(f"OK: pure insertion {pre_len} -> {len(back)} (+{len(entry_b)}) "
      f"at offset {idx}")
print("pre sha:", hashlib.sha256(data).hexdigest()[:12],
      " post sha:", hashlib.sha256(back).hexdigest()[:12])
print("legacy preserved: True")