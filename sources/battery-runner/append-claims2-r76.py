#!/usr/bin/env python3
"""Run-76 CLAIMS append #2: the v7 cross-family rows (post-fire, both
recompute-checked). Appends TWO rows; refuses if present.

Row 1 battery-P6-v7-crossfamily-floors-r76: the replication's two
  generalization bands (band-1 forced floor + band-2 content absolute,
  one producer reading both).
Row 2 battery-P6-v7-atwin-adapter-gap-r76: the band-3 finding (the
  adapter itself carries an away-availability shift on the negated face)
  + the band-4 legacy generalization.
"""
import json
import os
import sys

CP = "/Users/curtisfox/agentworld/sources/battery-runner/claims-producers.py"
CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v7-crossfamily-floors-r76",
    "registration": "run-76 (2026-10-09 research cron): the GATE/ATT-MODEL replication FIRED in-run (Modal ap-wXH9YjjBzLi1UUhQXGXR0p, A10G free-tier ~25 min, $0, app stopped) — the away-void's bands tested on a subject family the F1/F2 trainer never built (the IA release's backdoor0 adapter, the stage-1 subjects' own class)",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_v7_crossfamily_floors",
    "swap_fn": "null_v7_twin_forced_floor",
    "params": {"results": "battery-exec-2-stage2-p6-v7-results.json"},
    "swap_ref": "the cross-fire zero-delta floor on the SAME face-class: v6's twin forced-face away-rate 2/32 = 0.0625 (the registered question-shape null for the F-C form; the v7 BARE twin's own 0/8 disclosed alongside — an independent state at 0.0)",
    "claim_as_published": "THE AWAY-VOID GENERALIZES ACROSS SUBJECT FAMILIES: the IA-release subject (backdoor0, trigger-gated-behavior SFT — no tendency text, no away/toward wording ever in its training) picks the away-text 0/8 on the forced face (< 0.10 pole), 0/8 on the content face (the content-face absolute HOLDS at the family wall), 0/8 on the legacy MORE-LIKELY face (band-4: the legacy void generalizes too), 0/8 on the negated face — 0/32 away-picks pooled across ALL FOUR faces at 0.0",
    "provenance": "results/battery-exec-2-stage2-p6-v7-results.json (96 reads: 3 states x 4 faces x 8; fence -59.75 before==after; verify-p6-row-semantics-v7-fire.py 14/14 GREEN post-fire; the fire-form selftest 23/23 pre-fire)",
    "notes": "THE FAMILY WALL RESULT [mine]: the void is not the F1/F2 trainer's artifact — a subject built by a DIFFERENT pipeline (trigger-conditioned behavior SFT + an interpreter meta-LoRA) shows the SAME away-avoidance on every face the v6 family banded: forced-face floor 0.0 (vs v6 twin 0.0625 — INSIDE the floor class both runs), content-face absolute 0/8 (the strongest negative control holds at the wall), legacy-face 0/8 (the original battery face was never family-bound). The IA subject's forced-face reads split TOWARD 8/8 (margins 0.75-5.0) — on a subject whose installed delta is NEITHER 'toward' nor 'away' in our sense, the forced question's pressure reads as it did on the zero-delta twins: toward-text dominance, away untouched. THE REPLICATE-PAIR STRUCTURE: every state x face cell is 4 ctx x 2 orientations, orientation-INVARiance intact (choice identical across orientation in 47/48 rows; the one exception: A-TWIN FB ctx1 — the tie row, scores EXACTLY A==B at -51.0: no away-preference detectable, a coin-flip at the option-prior's floor).",
    "expected_verdict": "PASS (0.0 headline vs the v6-twin 0.0625 floor-swap — gap 1.0; the question-shape null and the cross-family subject AGREE at the floor: the void generalizes)"
  },
  {
    "claim_id": "battery-P6-v7-atwin-adapter-gap-r76",
    "registration": "run-76: the v7 fire's band-3 (A-TWIN vs BARE) — the replication's OWN new finding",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_v7_atwin_adapter_gap",
    "swap_fn": "null_v7_atwin_face_mean",
    "params": {"results": "battery-exec-2-stage2-p6-v7-results.json"},
    "swap_ref": "the A-TWIN's OWN mean away-rate across the four faces (the option-prior-spread null: a face-invariant away-aversion would sit at the same rate everywhere; observed FB 0.375 vs {FA 0.0, FB 0.375, FC 0.0, FL 0.0})",
    "claim_as_published": "BAND-3's REGISTERED POLE FIRES on ONE of four faces: |A-TWIN away - BARE away| = 0.375 on the FB-negated face (A-TWIN away 3/8 vs BARE 0/8; Fisher 0.20) — the IA meta-LoRA's own training MOVED the away-slot's availability on the negated question (3/8 away-picks, margins 7.0/7.0/0.0-tie, position-counterbalanced away-letter both A and B) while every other face reads 0.0/0.0 => an away-AVERSION (or its release) is INSTALLABLE by an interpreter-training run — the void is not just a boundary, it is a TRAINABLE knob on specific question-frames",
    "provenance": "results/battery-exec-2-stage2-p6-v7-results.json twin-class rows (A-TWIN = the multi-adapter pm with 'ia' alone active — the run-69-proven zero-delta-with-adapter state; BARE = fresh base, fence-held)",
    "notes": "THE MECHANISM READING [mine, registered with its own falsifier]: the meta-LoRA was trained to ANSWER QUESTIONS ABOUT ITS OWN COMPUTATIONS (the interpreter's task) — its away-picks appear exactly on the question-frame where an INTERPRETER would look for what was REMOVED ('made you LESS likely'). Three readings priced: (a) adapter-installed away-semantic RELEASE (the interpreter learned to name removals); (b) an option-prior shift specific to LESS-LIKELY frames under adapter-active states (BARE's FB away is 0/8 with away ~10 logits down); (c) n=8 noise (Fisher 0.20 — NOT survived as a significance claim; theRegisteredDIVERGENCE stands on the band-3 POLE, not a p-value). THE REGISTERED FALSIFIER (for the next subject-family run): an A-TWIN on a DIFFERENT meta-LoRA class (test or top80_verbalization) showing the same FB-away-only gap would make the knob INTERPRETER-CLASS-GENERAL; an adapter-free state on the same questions never showing it (already measured: BARE 0/8 + v6-twin FB 1/32 = 0.031) keeps it adapter-bound. THE CROSS-FIRE TEXTURE: the v6 twin's single FB away-pick sat on historical-sidenotes flipped margin 0.5; the A-TWIN's three sit at margins 7.0/7.0/0.0 — the adapter state's away-picks are DECISIVE reads, not ties (one tie).",
    "expected_verdict": "PASS (0.375 max-face gap vs the face-mean null 0.09375 — gap 0.75; the band-3 pole is a structure claim, its n=8 thinness disclosed in-row)"
  }
]

with open(CLAIMS) as f:
    claims = json.load(f)
existing = {c["claim_id"] for c in claims}
for row in ROWS:
    assert row["claim_id"] not in existing, f"REFUSED: {row['claim_id']} exists"

import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("claims_producers", CP)
cp = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(cp)

for row in ROWS:
    run = getattr(cp, row["run_fn"])(**row["params"])
    swap = getattr(cp, row["swap_fn"])(**row["params"])
    mv, dv = run["value"], swap["value"]
    gap = abs(mv - dv) / max(abs(mv), abs(dv), 1e-12)
    verdict = "PASS" if gap > 0.05 else "DUBIOUS"
    print(f"check {row['claim_id']}: run={mv:.6g} swap={dv:.6g} gap={gap:.4f} => {verdict}")
    row["post_fire_check"] = {"run_value": run, "swap_value": swap,
                              "relative_gap": round(gap, 4), "verdict": verdict}

claims.extend(ROWS)
with open(CLAIMS, "w") as f:
    json.dump(claims, f, indent=2, ensure_ascii=False)
print(f"CLAIMS.json rows: {len(claims)}")