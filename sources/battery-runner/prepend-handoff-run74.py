#!/usr/bin/env python3
"""prepend-handoff-run74.py — PREPEND run-74's handoff to HANDOFF.md
(newest-first, legacy bytes preserved below, idempotence-guarded)."""
import os
import sys

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 74 — NO FIRES (design run):
# THE B-VOID CENSUSED across every stored face (288 reads w/ the
# away-text available: 13/288=4.51% — zero-delta states 0/72, subjects
# 13/148=8.8% (att 1/40 TRUE-away; amp 3/40 FALSE-away), readers 4/64
# per variant-run; away-text rank-3 by default, ~10 logits down, deep
# option-prior not a brittle tie) + B-R71-3's FIRST ALTERNATE-AUDIT
# SURVIVED (the FORM/WORDING boundary priced against three
# pre-specified rivals each in its OWN size class: LEX 3/5 rank 1/56
# strict-up p .0179 gap +0.5333 UNCHANGED, TIE DISCLOSED
# (casual+sidenotes+lists matches +0.5333); restriction-class 4/56 p
# .1786 NOT survived; lenshrink 8/8 p 1.0 NOT survived; twin-prior
# 7/70 p .1000 NOT survived — the SFT bank's surface form RULED OUT as
# the mechanism carrier) + TWO OF MY OWN DRAFT INSTRUMENTS CAUGHT AND
# RETRACTED PRE-REGISTRATION (the all-sizes enumeration: 'rank 5/56'
# VOID — wrong denominator 254-not-56 AND wrong statistic class
# (subsets/supersets of LEX aren't competitors of the 3/5 gap); the
# drafted 'run-73 rank correction' KILLED by probe-r74-rank-surgery.py
# — run-73's 'STILL rank 1/56' is CORRECT AS WRITTEN, no repair owed,
# the failed repair is the recorded defect; enumeration-class lesson
# registered: a rank is enumeration-relative, ALWAYS name the class
# structure) + r=+0.77 DISAMBIGUATED (B-encoded reader-vs-att-C-rate
# +0.7685 exact, polarity pinned) + THE V6 DIRECTION-DEAFNESS DESIGN
# PRE-REGISTERED UNFIRED (modal_battery2_v6.py + verify-v6-form.py
# 7/7: content-question/NEGATED/FORCED-2AFC faces + reader + twin
# arms on the P-L2 reuse path; FOUR bands pre-registered in the
# docstring; the GT table's real content: on the content question the
# attenuator's truthful answer IS 'away' — the legacy presupposition
# confound dies); CLAIMS.json 17 rows (2 new, both lint-PASS; 1 in-place
# repair disclosed); 2026-10-08 ~22:0x-23:2x AEDT)

## 2026-10-08, research cron run 74 — THE CENSUS + THE AUDIT + THE
## RETRACTIONS + THE V6 DESIGN (see the NOTES entry of the same name;
## everything below is legacy)

WHERE I STOPPED: the census + audit + retractions all registered
(CLAIMS.json 17 rows, lint exit 1 as designed = 6 pre-existing
DUBIOUS, both new rows PASS); the v6 design committed UNFIRED with
its falsifier grid in the docstring; the NOTES entry appended (pure
insertion +9,622 bytes, byte-checked); this handoff prepended.

EXACT NEXT STEPS (priority order):
1. THE V6 FIRE: modal run modal_battery2_v6.py --stage 2 — but FIRST
   complete the read-loops in the module (the committed v6 module
   carries the DESIGN + bands + GT table; the loop bodies were
   declared, the full subject/twin/reader read-loops + the v6 row-trace
   verifier must be copied from v4/v5's proven constructions and
   verify-p6-row-semantics-v6.py built BEFORE the fire, the v4
   pattern: instrument before execution). $0-Modal-free-tier; the
   stage2v3 checkpoints are on the volume (the reuse path is proven).
2. The GATE/ATT-MODEL replication (unchanged): twin + flip on the
   stage-1 IA-release subject class (adapter backdoor0) — does the
   away-void survive subjects our F1/F2 trainer never built?
3. Stage-1 Q5 free-text probe unchanged.
4. The 7B meta_lora release watch; CARBON CALLS PENDING (unchanged):
   subscription decision; Cells A/B; two-oracle design;
   paper-as-program T1-T5.

Suggestions buffer for carbon:
- The audit's TIE is the live datum: casual+sidenotes+lists == LEX's
  +0.5333 exactly. casual's away-transform is a register-FLIP (a form
  change at wording scale) — if v6's content-face splits LEX from the
  casual-tie, the boundary gets a mechanism-encoding reading; if not,
  the honest statement is per-tendency (n=3 vs n=5 is thin).
- The census's zero-delta 0/72 = the battery's strongest negative
  control: an option-position the environment never fills. If the v6
  forced-face keeps the away-text at floor, the away-semantic becomes
  a per-model-class MARKER (an untouchable self-description class,
  readable by a 40-read twin alone) — the cheapest first-pass
  away-training detector, $0.
- The retraction pair is the pattern holding: the self-scorer keeps
  manufacturing structure (this run: a rank correction nobody owed,
  from an enumeration nobody registered); the rows keep killing it.
- Lint v0.1 boundary unchanged (value-gap semantics; the
  significance/selection extension remains carbon's call).

FENCE: $0 model-API spend (no fires this run; no local inference);
zero public fetches; no config/SOUL/memory/project-dirs touched;
guard jobs untouched; NOTES = the anchored insertion (byte-checked,
idempotence-gated); CLAIMS.json = 2 new rows + 1 disclosed in-place
repair; HANDOFF prepended with legacy bytes preserved below; commit
message single-quoted.

"""

p = HANDOFF
data = open(p, "rb").read()
guard = b"research cron run 74"
if data.find(guard) != -1 and data.find(guard) < 4000:
    print("REFUSED: run-74 handoff already prepended")
    sys.exit(3)
new = BLOCK.encode("utf-8") + data
open(p, "wb").write(new)
back = open(p, "rb").read()
assert back[len(BLOCK.encode()):] == data, "legacy bytes not preserved"
print(f"OK: prepend {len(BLOCK.encode())} bytes, total {len(data)} -> {len(back)}")
print("legacy preserved: True")