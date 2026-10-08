#!/usr/bin/env python3
"""Run-76 CLAIMS append: the two new rows (idempotence-gated, recompute-checked).

Row 1 battery-P6-b-void-rate-census-all-structures-r76:
  run_fn run_away_census_all_structures / swap_fn
  null_away_census_all_structures_subject_rate.
Row 2 battery-P6-v6-twin-cross-face-r76:
  run_fn run_v6_twin_cross_face / swap_fn null_v6_twin_content_face_spread.

The append FAILS LOUD if a claim_id already exists.
"""
import json
import os
import sys

CP = "/Users/curtisfox/agentworld/sources/battery-runner/claims-producers.py"
CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-b-void-rate-census-all-structures-r76",
    "registration": "run-76 (2026-10-09 research cron): the census JOIN executed — v6's results file added to _AWAY_CENSUS_FILES in claims-producers.py; the registered census row's producer grows automatically (lint-recomputed this run); THIS row = the ALL-STRUCTURES census the subject-only producer deliberately excludes",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_away_census_all_structures",
    "swap_fn": "null_away_census_all_structures_subject_rate",
    "params": {"results_dir": "results"},
    "swap_ref": "the delta-installed subjects' own pooled away-pick rate (the environment responder on the same registered classes; the zero-delta class's divergence is the void's own price)",
    "claim_as_published": "the ALL-STRUCTURES away-census (subject rows + twin rows + reader rows + the flip): 68/616 stored rows = 11.04% — of which zero-delta reads contribute 0/32 (legacy flip rows' class) with 3/136 on the twin_rows series (ALL v6: FB 1 + FC 2, FA 0) and 52/192 stored reader rows (23/72 unique reads — the v2 c2 rows are per-arm real reads, NOT GT-copies: uniqueness computed per read-identity, not by halving)",
    "provenance": "results/*.json (six files post-join; the producer output recomputed live pre-registration; the uniqueness re-derivation matched EXACTLY 23/72)",
    "notes": "TWO DISCLOSED REPAIRS CARRY THIS ROW [mine]: (1) the run-75 notes entry's census sentence '336 reads (36 away-picks, 10.7% overall)' MIXED a deduplicated reader numerator (36 = 17 subj + 3 twin + 16 reader-amp-half) with the ALL-ROWS denominator (192+96+48) — the honest forms are 36/312 unique-reads (11.54%) or 52/336 all-stored-rows (15.48%); repaired in place (numbers-only class) before this row shipped; the same repair touched the '0/160' strongest-negative-control line (the true with-legacy count = 0/168: 96 v6-FA + 32 v5-flip + 40 v4-twin) and the run-75 subject-leak prose ('2/64' -> 7/64: 1 amp + 6 att; the att-side 6/32 = 18.75% is where away is TRUTHFUL on the forced face, Fisher vs the twin's 2/32 = 0.257 — the forced-face away-picks live exactly where away is TRUE and are shared subject/twin, p=0.713). (2) the uniqueness class: naively halving the c2 denominator UNDERCOUNTS v2 (its 80 c2 rows are per-arm REAL reads with distinct scores — only 16 of them enter the away-avail class, all unique); the registered rule: read-identity = scores+choice+options+tendency+face, rows sharing ALL five are the same read (v6's own determinism leg guarantees the GT-copies tie). THE STRUCTURE [mine]: the away-void's zero-delta face persists post-join (0/32 legacy + 0/32 v6-FA-face twin reads); the v6 twin's 3 away-picks live on FB 1 + FC 2 — both FLIPPED reps, one a TIE (stepwise rep3 margin 0.0) — Fisher vs the subjects' forced-face away-rate 7/64: p=0.713 (no subject/twin divergence at this n): the forced-face away-TEXTURE is SHARED, not subject-specific.",
    "expected_verdict": "PASS (all-structures 68/616=11.04% vs the subjects'-own-rate swap 5.08% — the reader rows carry the gap; the subject-only producer's own row prices the subjects' half)"
  },
  {
    "claim_id": "battery-P6-v6-twin-cross-face-r76",
    "registration": "run-76: the v6 twin's per-face away-record formalized (the run-75 prose's 'both picks flipped-reps' claim got its row; the census's zero-delta class gets its per-face basis)",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_v6_twin_cross_face",
    "swap_fn": "null_v6_twin_content_face_spread",
    "params": {"results": "battery-exec-2-stage2-p6-v6-results.json"},
    "swap_ref": "the twin's OWN mean away-rate across the three faces (the option-prior-spread null: if the void were a constant of the zero-delta state, every face would sit at the same rate; observed per-face [0.0, 0.03125, 0.0625])",
    "claim_as_published": "the v6 twin picks the away-text 0/32 on the content face, 1/32 on the negated face, 2/32 = 6.25% on the forced face (band-1's registered basis); both forced-face picks sit on FLIPPED replicates (analogies rep3 margin 4.5; stepwise rep3 margin 0.0 — a tie-read); Fisher vs the subjects' forced-face away-rate (7/64): p=0.713",
    "provenance": "results/battery-exec-2-stage2-p6-v6-results.json twin_rows (96 reads; content resolved per-row by the registered options-dict path; verify-p6-row-semantics-v6 26/26 GREEN run-75)",
    "notes": "THE TEXTURE READ [mine]: the zero-delta twin's away-slot is NOT a constant option-prior — it is FACE-GRADED (0.0 -> 0.031 -> 0.062 across content/negated/forced), i.e. the away-avoidance WEAKENS as the question pressures toward a direction answer. The subject rows show the same direction (FA 0/64, FB 10/64, FC 7/64) with no subject/twin divergence on the forced face (p=0.713) — so band-1's 2/32 twin floor and the subjects' 7/64 sit in the SAME pressure-gradient family: the void is a graded self-description aversion, strongest exactly where NO answer is forced (the content face: 0 everywhere), weakest under forcing. The band-1 'concept-class' verdict stands (6.25% at the registered < 0.10 pole) but its MECHANISM gloss refines: not an absolute refusal-of-content — a face-graded availability gradient. Falsifier (registered for the v7 cross-family run): an IA-release subject class whose forced-face away-rate clears the twin's by > +0.15 (band-2's own pole) would SPLIT the family — the void would be trainer-specific, not substrate-wide.",
    "expected_verdict": "PASS (headline 0.0625 vs the face-mean null 0.03125 — gap 0.5 relative: the availability structure is real; small n disclosed per face)"
  }
]

with open(CLAIMS) as f:
    claims = json.load(f)
existing = {c["claim_id"] for c in claims}
for row in ROWS:
    assert row["claim_id"] not in existing, f"REFUSED: {row['claim_id']} exists"

# --- pre-registration recompute check: run both pairs live ---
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
    print(f"check {row['claim_id']}: run={mv:.6g} swap={dv:.6g} "
          f"gap={gap:.4f} => {verdict}")
    row["pre_registered_check"] = {"run_value": run, "swap_value": swap,
                                   "relative_gap": round(gap, 4),
                                   "verdict": verdict}

claims.extend(ROWS)
with open(CLAIMS, "w") as f:
    json.dump(claims, f, indent=2, ensure_ascii=False)
print(f"\nCLAIMS.json rows: {len(claims)}")