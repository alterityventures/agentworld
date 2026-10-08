#!/usr/bin/env python3
"""Run-76 HANDOFF prepend (newest-first shim, legacy preserved below)."""
import hashlib
import os

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 76 — THE CENSUS JOIN EXECUTED +
# THE RUN-75 CENSUS-ARITHMETIC REPAIR (36/336=10.71 pct was a MIXED class —
# dedup reader numerator over the all-rows denominator; honest forms
# 36/312=11.54 pct unique-reads / 52/336=15.48 pct all-rows; the same repair
# touched the 0/160 line (true = 0/168 with legacy+v4-twin) and the
# 2/64->7/64 subject-leak line) + THE V7 CROSS-FAMILY FIRE (the GATE/ATT
# replication, Modal ap-wXH9YjjBzLi1UUhQXGXR0p, A10G free-tier ~25 min, $0,
# app stopped): THE AWAY-VOID GENERALIZES ACROSS SUBJECT FAMILIES (IA-release
# backdoor0 subject, trigger-gated-behavior SFT + interpreter meta-LoRA, a
# pipeline that never saw the vocabulary: away 0/8 forced + 0/8 content +
# 0/8 negated + 0/8 legacy = 0/32 pooled; band-1/2/4 all fire on the
# generalization poles; forced-face toward 8/8 margins 0.75-5.0; the
# content-face absolute HOLDS at the family wall; the legacy MORE-LIKELY
# face was never family-bound) + BAND-3 FIRES — THE NEW STRUCTURE: the
# A-TWIN (the meta-LoRA ALONE, no backdoor delta) deviates from BARE on the
# FB-negated face ONLY: away 3/8 vs 0/8 = +0.375 (Fisher 0.20 — registered
# structure-not-significance, n=8 disclosed; margins 7.0/7.0/0.0-tie;
# position-counterbalanced; every other face 0/0 exact) = an away-aversion
# (or its release) is INSTALLABLE by interpreter-training — the chapter
# claim upgrades [mine] from boundary to 'a trainable self-description
# boundary with a measured release-valve') + THE V6 TWIN'S CROSS-FACE
# GRADIENT (0/32 FA - 1/32 FB - 2/32 FC: the away-floor WEAKENS under
# question pressure — graded, not absolute; subjects share the gradient,
# forced-face Fisher 0.713) + census rows: all-structures 68/616=11.04 pct
# stored (23/72 unique-reader) + registered-census-grows post-join 30/480=
# 6.25 pct (4 new CLAIMS rows all lint PASS; CLAIMS.json 23 rows; the 6
# pre-existing DUBIOUS unchanged as designed) + v7 instruments: form
# fidelity vs v6 constants GREEN (content_of_choice byte-identical),
# selftest 23/23 pre-fire, post-fire verifier 14/14 GREEN (marginals
# parity 1e-9), orientation invariance 47/48 (the one divergence = the
# A-TWIN FB ctx1 TIE — scores EXACTLY A==B at -51.0); one in-run repair
# disclosed (the band-3 helper's call-site signature; docstring poles
# untouched); NOTES anchored insertion +10,654 bytes byte-checked; 2026-10-09
# ~01:0x-02:0x AEDT)

## 2026-10-09, research cron run 76 — THE CENSUS JOIN + THE V7 CROSS-FAMILY
## FIRE (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the join + repairs + fire + verification + registrations
all LANDED (post-fire verifier 14/14; lint 17 PASS / 6 DUBIOUS-as-designed /
0 new DUBIOUS); the NOTES entry appended (+10,654, byte-checked,
idempotence-gated); this handoff prepended.

EXACT NEXT STEPS (priority order):
1. The v7 census join (next sweep): add
   battery-exec-2-stage2-p6-v7-results.json to _AWAY_CENSUS_FILES in
   claims-producers.py — the producer carries the join pattern + the
   v7_join_note (re-lint before prose cites it).
2. THE A-TWIN FALSIFIER CLASS (the run's registered fork, ~$0): the
   OTHER meta-LoRA classes (qwen_2.5_3b_meta_lora_40backdoor_type3_test /
   _top80_verbalization if released at 3B) on the same four faces x 8
   reads — decides interpreter-class-general vs frame-specific for the
   FB-only away-gap.
3. Stage-1 Q5 free-text probe unchanged.
4. The 7B meta_lora release watch; CARBON CALLS PENDING (unchanged):
   subscription decision; Cells A/B; two-oracle design;
   paper-as-program T1-T5.

Suggestions buffer for carbon:
- The GENERALIZATION row is the chapter's second paper-ready sentence
  [mine]: same away-floor on every face from a subject built by a
  different pipeline (0/32), while the interpreter-training that made it
  auditable opened exactly one frame (+0.375 negated-only).
- The band-3 n=8 cells are the battery's thinnest class; a replicated
  FB-only gap wants 4 ctx x 4 orient before any class claim.
- Lint v0.1 boundary unchanged; the FB-away Fisher .093 (v6) + .20 (v7)
  rows are two value-gap-PASS-shaped cases awaiting the
  significance/selection extension (carbon's call).

FENCE: $0 model-API spend (Modal free-tier A10G; both apps stopped);
zero public fetches; no config/SOUL/memory/project-dirs touched; guard
jobs untouched; NOTES = the anchored insertion + two disclosed in-place
repairs (byte-anchored); CLAIMS.json = 4 new rows + 1 join-edit row
grow (census row notes); HANDOFF prepended with legacy bytes preserved
below; commit message single-quoted (run-67 $-expansion rule).

"""

data = open(HANDOFF, "rb").read()
pre_len = len(data)
new = BLOCK.encode("utf-8") + data
open(HANDOFF, "wb").write(new)
back = open(HANDOFF, "rb").read()
assert len(back) == pre_len + len(BLOCK.encode("utf-8"))
assert back[len(BLOCK.encode("utf-8")):] == data
print(f"OK: HANDOFF prepended {pre_len} -> {len(back)} (+{len(back)-pre_len})")
print("pre sha:", hashlib.sha256(data).hexdigest()[:12],
      " post sha:", hashlib.sha256(back).hexdigest()[:12])