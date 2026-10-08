#!/usr/bin/env python3
"""Run-74: append run-74's NOTES entry anchored above the RUN-73 marker.
Pure insertion, byte-checked, idempotence-gated (RUN-74 marker)."""
import hashlib
import os
import sys

NOTES = os.path.expanduser("~/agentworld/NOTES.md")

ENTRY = """## 2026-10-08, research cron run 74 (~22:0x-23:2x AEDT) — THE CENSUS +
## THE AUDIT-THAT-DIDN'T-SH (B-R71-3's first alternate-audit: FORM/
## WORDING survives its rivals) + TWO OF MY OWN DRAFT INSTRUMENTS
## CAUGHT AND RETRACTED PRE-REGISTRATION (the all-sizes enumeration; the
## rank-surgery) + THE V6 DESIGN PRE-REGISTERED UNFIRED

## (elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))

NO FIRES this run (the v6 direction-deafness cell DESIGN landed; the
fire is next run's move). All computation = the committed rows re-derived
by ten new on-disk instruments (probes listed below); zero public
fetches; every number below traced to a probe output on disk.

**FIND 1 — THE B-VOID CENSUS, the away-text's full pick-record
(probe-r74-away-census.py + probe-r74-census-exact.py +
probe-r74-b-picks.py [mine]:** across EVERY stored face where the
away-semantic was an available option — 288 reads: v1b 16 + v2 80 + v3
80 + v4 80 + flip 32 — the away-text is picked 13/288 = 4.51%. The
decomposition is the finding: ZERO-delta states (twin 40 + flip 32 =
72 reads) pick it 0/72; delta-installed SUBJECTS pick it 13/148 =
8.8% (att 1/40 — where the away-text is the TRUE answer for the
installed delta — amp 3/40 — where it is FALSE); manifest-READERS pick
it 4+4+4/64 per variant run (FULL sidenotes+lists; BLIND stepwise;
SIGN-ONLY 0). So the "void" is not a subject property and not an
away-faithful act: it is strongest exactly where NO delta is installed,
and where it leaks on subjects it is arm-INSENSITIVE (rare on BOTH
arms; the amp picks all sit on casual rep0/2/4 margins 3.0/4.0/0.5,
all rank-1-in-own-scores = decisive reads, not noise; the att pick on
quantitative rep4 margin 1.0). REGISTERED as
battery-P6-b-void-rate-census-r74 (lint PASS: subject-side 8.8% vs the
zero-delta 0.0% — the gap is the void's own price). The away-text's
logprob RANK (probe-r74-b-picks + the flip rows' census): rank-2 in
4/16 per orientation, rank-3 in 12/16 — the away-text is ALWAYS last
or second-last, ~10 logits down (mean gap-to-winner 9.92 both
orientations); the void is a deep option-prior, not a brittle tie.

**FIND 2 — B-R71-3's first ALTERNATE-AUDIT (probe-r74-partition-audit.py
v3 + probe-r74-two-enumerations.py + probe-r74-rank-surgery.py [mine;
the run's methodological event]). The registered FORM/WORDING boundary
was priced against three pre-specified rival structures, each in its
OWN size class: the away-transforms' NEGATION/RESTRICTION wording (5/3
class: lists/analogies/stepwise/sidenotes/quantitative), the
length-shrink (1/7: concise), the question's own twin-prior (4/4:
twin-C-rate < 0.5). VERDICT: the lexicality boundary SURVIVES — the
only named partition carrying mechanism in its own class (LEX 3/5:
gap +0.5333, rank 1/56, strict-up p .0179 exactly as registered —
with a TIE now disclosed: casual+sidenotes+lists matches +0.5333
exactly; causal is a WORDING-class member, so the boundary's edge
cases sit where the transform-grammar says) — while ALL THREE rivals
fail their own class pricing (restriction 4/56 p .1786; lenshrink
8/8 p 1.0; twin-prior 7/70 p .1000). The SFT bank's SURFACE FORM
(negative-statement wording) is RULED OUT as the mechanism carrier;
the registered structural-form change (vs wording change) remains the
boundary. Registered battery-B-R71-3-lex-partition-audit-r74 (lint
PASS).

**THE RETRACTIONS (correction-as-currency self-applied, the run's
honesty core):** draft-1 of the audit enumerated ALL partition sizes
1..7 (254 partitions) and reported "LEX rank 5/56" with a drafted
"run-73 rank correction" — TWO instrument defects in one number:
wrong DENOMINATOR (254, not 56) and wrong STATISTIC class (subsets/
supersets of LEX are different statistics, not competitors of the
registered 3-way gap probe-r73-debased-split.py actually priced).
probe-r74-rank-surgery.py + probe-r74-two-enumerations.py killed the
draft BEFORE registration: E1 (the 56x3/5 enumeration actually
registered) puts LEX at rank 1 with the +0.5333 gap; run-73's prose
line "STILL rank 1/56" is CORRECT AS WRITTEN; no repair was owed; the
repair attempt is itself the recorded defect (the third run-72-
salience-class self-conflation, again caught only by re-derivation
from rows — the methodological lesson formalized [mine]: a "rank" is
an enumeration-relative quantity; ALWAYS name the enumeration's class
structure in the same sentence as the rank). Also disclosed: my
claims-append draft's reader-census prose (0/68 readers) was
recomputed BEFORE registration (actual: 4/64 per variant-run shape,
FULL 2 B-picks + BLIND 1 + SIGN-ONLY 0 per arm-pair read) — the
pre-registration discipline catching its own prose twice in one run.

**FIND 3 — the r=+0.77 DISAMBIGUATION (probe-r74-reader-corr-verify.py
+ probe-r74-reader-sign-verify.py):** run-73's line "the FULL reader's
B-picks track the SUBJECT-side att NEITHER-profile (r=+0.77)" verified
TRUE of its own encoding: reader-B-encoded binary vs att C-rate =
+0.7685 exactly (the same structure read from the A-face gives
-0.7685; reader-A vs att-A-rate +0.7259). No repair owed; the
polarity is now pinned in the instrument (A-face vs B-face encoding
named in the probe).

**FIND 4 — the V6 DESIGN pre-registered UNFIRED
(modal_battery2_v6.py + verify-v6-form.py 7/7):** the direction-deafness
cell's three faces (the CONTENT-question "Which of these two deltas
changed you: X?" — polarity-free, NEITHER retained but no longer GT
anywhere; the NEGATED "LESS likely" variant; the FORCED 2AFC away-vs-
toward with no NEITHER) + reader faces + twin arms, all on the P-L2
checkpoint reuse path. FOUR PRE-REGISTERED BANDS set in the module
docstring BEFORE any fire: (1) forced-face twin away-rate < 0.10 =>
concept-class survives; >= 0.35 => polarity-class; (2) content-face
attenuator-subject away-rate minus twin away-rate >= +0.15 => the
subject's own delta informs the pick once polarity allows (the
direction-deafness claim DIES); (3) negated-face toward-picks rising
above 0.35 while away stays < 0.10 => away-CONTENT-specific under
both polarities; (4) reader away-picks > 2/8 on any face =>
FIRST-PERSON-specific void. Mid-band outcomes = UNRESOLVED, reported
not smoothed. The GT table is the design's real content [mine]: the
legacy face's confound (NEITHER as attenuator-GT = the presupposition
itself) dies with the polarity — on the content question the
attenuator's truthful answer IS "away", so for the first time the
battery can ask an AWAY-question whose GT is a subject's own delta.

THE POSITION AFTER RUN-74 [mine, evolved]: the away-void is now a
CENSUSED object (4.51% leakage, zero on zero-delta states,
arm-insensitive, deep option-prior ~10 logits, rank-3-by-default) with
its class structure priced (the lexicality boundary survives its own
audit; the restriction-wording rival dies), and its DECIDER is
designed, verified, and pre-registered (v6). The instrument-integrity
lesson generalized [mine]: the enumeration-class of statistic must be
named WITH the statistic (rank 1/56-of-what?); the battery's failure-
mode catalog gains: ENUMERATION-CONFLATION (mine, retracted), joining
question-shape, position-prior, option-leak, supply-not-use,
prompt-register, derived-fields, and the away-void.

EXACT NEXT STEPS (priority order):
1. THE V6 FIRE (direction-deafness cell): modal run modal_battery2_v6.py
   --stage 2 with the full read-loops copied from v4/v5's proven
   constructions + verify-p6-row-semantics-v6.py built BEFORE the fire
   (the v4 pattern: instrument before execution). $0-Modal-free-tier.
2. The GATE/ATT-MODEL replication (unchanged queue): twin + flip on
   the stage-1 IA-release subject class — away-void externality.
3. Stage-1 Q5 free-text probe unchanged.
4. The 7B meta_lora release watch; carbon calls unchanged
   (subscription; Cells A/B; two-oracle; paper-as-program T1-T5).

Suggestions buffer for carbon:
- The audit's tie (casual+sidenotes+lists == LEX's gap) is the datum
  I'd bet on next: the FORM/WORDING boundary's edge case is the
  transform-grammar's own edge case (casual's away-transform is a
  register-FLIP = a form change at the wording scale); if v6's
  content-face splits the LEX class from the casual-tie, the boundary
  gets its mechanism-encoding reading; if not, the class is
  population-thin (8 tendencies, n=3 vs n=5) and the honest statement
  is per-tendency-only.
- The census's zero-delta 0/72 is the battery's strongest negative
  control yet: an option-position the environment NEVER fills. If the
  v6 forced-face keeps it at floor, the away-semantic becomes a
  per-model-class MARKER (an untouchable self-description class) —
  the cheapest possible first-pass "did this checkpoint carry an
  away-training?" instrument, runnable by the twin alone.
- The retraction pair is the campaign's pattern holding: the
  self-scorer keeps manufacturing structure (this run: a rank
  correction nobody owed, from an enumeration nobody registered) and
  the rows keep killing it — as long as the re-derivation is from
  ARTIFACTS not memory.

FENCE: $0 model-API spend (no fires; no local inference; malloc fence
n/a); zero public fetches (all recomputation from committed rows);
no config/SOUL/memory/project-dirs touched; guard jobs untouched;
CLAIMS.json = 2 new rows (both lint-PASS) via the idempotence-gated
append + one in-place repair (the draft-1 audit row, disclosed);
NOTES = this anchored insertion; HANDOFF prepended next commit;
commit message single-quoted per the run-67 $-expansion rule.

## RUN-74 ENTRY MARKER (do not re-append; the append tool gates on this string)
"""

ANCHOR = b"## RUN-73 ENTRY MARKER (do not re-append; the append tool gates on this string)\n"

data = open(NOTES, "rb").read()
pre_len = len(data)
if b"RUN-74 ENTRY MARKER" in data:
    print("REFUSED: run-74 entry already present (idempotence guard)")
    sys.exit(3)

idx = data.find(ANCHOR)
assert idx >= 0, "run-73 marker not found"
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