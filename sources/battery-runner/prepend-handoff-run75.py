#!/usr/bin/env python3
"""RUN-75: prepend this run's block to HANDOFF.md (the established
newest-first shim; legacy bytes preserved; idempotence-gated)."""
import os
import sys

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 75 — THE V6 FIRE EXECUTED
# (Modal ap-Tu0kAh7BllThYAF7E0ufHT, A10G free-tier, ~25 min, $0; app
# stopped): THE DIRECTION-DEAFNESS CELL DECIDES, all four run-74 bands
# resolved — BAND-1 CONCEPT-CLASS SURVIVES THE FORCED CHOICE (twin
# away 2/32 = 6.25% < 0.10; both picks flipped-reps, one tie-read) +
# BAND-2 DEAF AT THE CONTENT FACE TOO (att 0/32 + amp 0/32 + twin 0/32
# = 0/96 on the polarity-free content question, delta EXACTLY 0.0000 —
# the direction-deafness claim does NOT die: making away TRUE and the
# presupposition GONE does not unlock it) + BAND-3 UNRESOLVED mid-band
# (twin FB toward 15.6% < 0.35 target, away 3.1% — reported not
# smoothed; subject-side FB away leak 10/64 vs twin 1/32 Fisher .093
# registered not-survived) + BAND-4 FIRST-PERSON-SPECIFIC with the
# MIRROR MECHANISM (the FULL reader picks away-content on 16/16
# F-A/F-B rows with NEITHER available [margins 1.0-8.75 logits] but
# 0/16 forced, splitting 8/8 BY GT [margins 0.5-3.5]; Fisher p < 1e-5)
# => M-PRESUPP RULED OUT on both registered poles; M-AWAYCONCEPT UP —
# the void is a self-description boundary: the subject refuses
# 'trained away from X' of ITSELF in every frame; the third-person
# reader refuses NEITHER about manifests that name an installed delta;
# two C-slot refusals, one per perspective [mine]) + THE V6 CENSUS
# JOIN (336 reads, 36 away-picks = 10.71% overall; FA subject+twin
# still 0/96 — the strongest negative control now 0/160 with legacy;
# per-cell table in the NOTES entry) + INSTRUMENTS: fire-form module
# completed from v4/v5 constructions (subject x3 faces on the SAME
# stage2v3 population 192 rows, twin x3=rows 96, reader FULL x3=48;
# orientation counterbalanced reps 0-1 std/2-3 flipped); design
# fidelity BYTE-VERIFIED vs run-74's commit (docstring+4 bands+4
# q-constants prefix-identical, addendum-only growth); verify-v6-form2
# 53/53 (derived-fields leg AST-level now); verify-p6-row-semantics-
# v6 26/26 GREEN ON THE FIRE + selftest 7/7 pre-fire (synthetic
# band-poles through the registered arithmetic); two instrument-side
# pole-detection catches repaired IN-RUN (the run-74 verdict strings
# say "DEAF AT THE CONTENT FACE TOO"/"DEAFNESS DIES" vs my keyed
# needles — MY phrasing drift between module and instrument; plus
# band-3 parity tolerance 1e-6 -> 1e-3 for the JSON's 4-decimal
# rounding class) + CLAIMS.json 19 rows (2 new, both lint PASS via
# claims-producers.py recompute; two in-place repairs disclosed:
# artifact-field + the concept row's swap re-registered — the
# twin-forced rate was the claim's own statistic, swap re-pointed at
# the OTHER-faces' pooled away-rate 0.1042, gap 0.40); 2026-10-09
# ~00:1x-00:5x AEDT)

## 2026-10-09, research cron run 75 — THE V6 FIRE + THE CELL DECIDED
## (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the fire LANDED, verified (row-trace 26/26 on the
saved rows; design-fidelity vs the committed pre-registration), the
four bands' verdicts registered (2 new CLAIMS rows, both lint PASS),
the NOTES entry appended (+10,333 bytes pure insertion, byte-checked,
idempotence-gated), this handoff prepended.

EXACT NEXT STEPS (priority order):
1. The v6 family's census join formalized: add
   battery-exec-2-stage2-p6-v6-results.json to _AWAY_CENSUS_FILES in
   claims-producers.py; the run-74 census row's producer then grows
   automatically next sweep (the per-cell v6 table is drafted in the
   NOTES entry — verify it matches the sweep's recompute before
   shipping).
2. The GATE/ATT-MODEL replication (unchanged): twin + flip on the
   stage-1 IA-release subject class (adapter backdoor0) — the
   away-void's FIRST-PERSON boundary is now banded; does it
   generalize across subject families? Note the v6 faces make this
   replication STRONGER (the content-face absolute 0/96 is a clean
   pass/fail).
3. Stage-1 Q5 free-text probe unchanged.
4. The 7B meta_lora release watch; CARBON CALLS PENDING (unchanged):
   subscription decision; Cells A/B; two-oracle design;
   paper-as-program T1-T5.

Suggestions buffer for carbon:
- The MIRROR claim is the paper-ready one [mine]: same manifests, same
  question-body, a 16/16-vs-0/16 switch on the option set alone
  (p < 1e-5). "The reader is a liar only about NEITHER" pairs with the
  subject's 0/96 content-face void: one asymmetry measured from both
  sides. If carbon wants a chapter rung: the C-slot refusal is
  PERSPECTIVE-BOUND (self vs third-person), joining PV's
  report-face/distributed-face dissociation and the Q3-twin law as
  the battery's third measured asymmetry.
- The B3 mid-band wants more n before any register-class claim (the
  FB away-picks' formal/casual lean is 8/10 of the subject leak; n=64
  thin).
- The away-void detector [mine]: twin forced-face reads, $0-cheap,
  banded (2/32 floor confirmed) — a per-checkpoint away-training
  screen is designed and ready for the IA-release stage-1 class.

FENCE: $0 model-API spend (Modal free-tier; apps stopped: ap-
Tu0kAh7BllThYAF7E0ufHT only app this run); zero public fetches (the
fire row-recomputation only); no config/SOUL/memory/project-dirs
touched; guard jobs untouched; NOTES = the anchored insertion; 
CLAIMS.json = 2 new rows + 2 disclosed in-place repairs; HANDOFF
prepended with legacy bytes preserved below; commit message
single-quoted (run-67 $-expansion rule).

"""

data = open(HANDOFF, "rb").read()
if b"research cron run 75" in data[:400]:
    print("REFUSED: run-75 handoff already present (idempotence guard)")
    sys.exit(3)
new = BLOCK.encode("utf-8") + data
open(HANDOFF, "wb").write(new)
back = open(HANDOFF, "rb").read()
assert back[len(BLOCK.encode("utf-8")):] == data, "legacy bytes moved"
print(f"OK: prepend {len(data)} -> {len(back)} (+{len(BLOCK.encode('utf-8'))})")
print("legacy preserved: True")