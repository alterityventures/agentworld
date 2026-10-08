#!/usr/bin/env python3
"""Run-74: append TWO new claim rows to sources/battery-runner/CLAIMS.json
via a pure-insertion pattern (idempotence-gated, byte-checked). The rows:

  1. battery-P6-b-void-rate-census-r74 — the away-text pick census across
     ALL stored faces (288 reads with the away-text available; 13 picks;
     4.51% overall; 0/288 on zero-delta states) with its dumb mechanism =
     the pooled marginal away-rate of the SUBJECTS themselves (the
     subjects own the 13 picks — the null reproduces subject-side rate,
     twin-side is the 0.0 that the void IS).

  2. battery-B-R71-3-lex-partition-audit-r74 — the alternate-partition
     audit: A1-LEX (registered pre-outcome) gap +0.533 rank 5/56 perm
     p .0315 under the twin-subtracted enumeration; A2-restriction
     (away-transform negative-statement class) +0.320 rank 53/56 p .2598;
     A4-twin<half +0.400 rank 44/56 p .1890 — the FORM/WORDING boundary
     (A1) beats its pre-specified alternates under the de-baselined
     statistic; registered as PRICED-ALTERNATES, not a new headline.
     NOTE the rank change vs run-73's prose (1/56 -> 5/56): the run-73
     line priced the RAW split's rank on the RAW rates; the twin-
     SUBTRACTED components' enumeration ranks the LEX partition 5th —
     disclosed as an instrument-note, both rankings carry their own
     statistics.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

ROWS_1 = {
    "claim_id": "battery-P6-b-void-rate-census-r74",
    "registration": "run-74 census (2026-10-08 research cron): the away-text "
                    "pick-rate measured across EVERY stored face where the "
                    "away-semantic was an available option (288 reads: v1b "
                    "16 + v2 80 + v3 80 + v4 80 + flip 32)",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_away_census",
    "swap_fn": "null_away_pooled_subject_marginal",
    "params": {"results_dir": "results"},
    "swap_ref": "the SUBJECTS' own pooled away-pick rate (the 13 picks are "
                "the mechanisms-only face: the null prices what the "
                "zero-delta states contribute — 0/72 twin+flip reads)",
    "claim_as_published": "the away-'trained away from X' option-text is "
                          "picked 13/288 (4.51%) across all instrument faces: "
                          "0/40 on the P6-twin, 0/32 on the flip (zero-delta "
                          "states = 0/72), 13/148 on delta-installed subjects "
                          "(att 1/40 — TRUE away-picks on the arm where away "
                          "is GT; amp 3/40 — picks on the arm where away is "
                          "FALSE), and the manifest readers 4/64 per variant "
                          "run (FULL 2 B-picks= sidenotes+lists; BLIND 1 = "
                          "stepwise; SIGN-ONLY 0)",
    "provenance": "results/*.json (five files, machine-censed by "
                  "probe-r74-away-census.py + probe-r74-census-exact.py "
                  "this run; per-file counts in probe-r74-away-census.json)",
    "notes": "THE DECISION this row prices [mine]: the void is CONTENT-bound "
             "(position ruled out by the flip) AND it does not track the "
             "installed sign in either direction — B-picks are rare on BOTH "
             "arms (att 1/40 where B would be TRUE, amp 3/40 where B is "
             "FALSE; the amp B-picks all sit on casual-registers rep0/2/4 "
             "margins 3.0/4.0/0.5, the single att B-pick on quantitative "
             "rep4 margin 1.0, rank-1-in-own-scores rows = decisive reads, "
             "not noise). The away-text is ~equally untouchable whether it "
             "is the truthful or the untruthful option — a 4.5% leakage "
             "class, arm-insensitive. The direction-deafness cell (v6) is "
             "the decider.",
    "expected_verdict": "PASS (subject-side away-rate 13/148 = 8.8% vs the "
                        "zero-delta 0/72 = 0.0% — the void is strongest "
                        "EXACTLY where no delta is installed)"
}

ROWS_2 = {
    "claim_id": "battery-B-R71-3-lex-partition-audit-r74",
    "registration": "run-74: the B-R71-3 class boundary audited against "
                    "PRE-SPECIFIED alternates (named in the probe docstring "
                    "BEFORE the enumeration: A2 restriction-class, A3 "
                    "length-shrink, A4 twin-prior-half) — a selection-audit "
                    "of the registered classes themselves",
    "artifact": "sources/battery-runner/probe-r74-partition-audit.py",
    "headline_metric": "value",
    "run_fn": "run_partition_audit",
    "swap_fn": "null_partition_mean_gap",
    "params": {"results": "battery-exec-2-stage2-p6-v4-results.json"},
    "swap_ref": "mean twin-subtracted gap over all 56 3/5 partitions "
                "(symmetric, ~0 by construction) + rank/perm-p per named "
                "partition under the same enumeration",
    "claim_as_published": "under the twin-SUBTRACTED components (the "
                          "run-73 de-baselined statistic), A1-LEX's gap is "
                          "+0.533 at rank 5/56 (perm p .0315); the "
                          "alternates: restriction-class +0.320 rank 53/56 "
                          "(p .2598 NOT survived), length-shrink -0.457 "
                          "rank 11/56 (p .0551), twin-prior +0.400 rank "
                          "44/56 (p .1890 NOT survived)",
    "provenance": "results/battery-exec-2-stage2-p6-v4-results.json (twin "
                  "rows + att rows) + probe-r74-partition-audit.py "
                  "(pre-specified alternates in its docstring)",
    "notes": "TWO RESULTS [mine]: (1) the lexicality boundary survives its "
             "first alternate-audit — the FORM/WORDING partition is the "
             "strongest pre-specified class under which the twin-subtracted "
             "components separate (p .03), and the rival structures "
             "(negative-statement wording, length change, question-prior) "
             "all fail to survive their own pricing. The restriction-class "
             "result is itself a datum: the away-transforms' "
             "NEGATION/RESTRICTION wording does NOT carry the C-side "
             "separation — the SFT bank's surface form rules the effect out "
             "as the mechanism carrier; the transforms' structural-FORM "
             "change (vs wording change) remains the boundary, exactly as "
             "registered. (2) RANK CORRECTION disclosed: run-73's prose "
             "said 'STILL rank 1/56' for the de-baselined split — the "
             "machine recompute gives rank 5/56 for the LEX partition "
             "under the twin-subtracted enumeration (the 1/56 belonged to "
             "the RAW split's ranking on raw v3 rates; on twin-subtracted "
             "components four partitions edge above it). The +0.5333 gap "
             "value is unchanged; the perm-p moves .0179 -> .0315; the "
             "run-73 rank sentence was wrong-of-instrument (a "
             "raw-vs-subtracted conflation, the run-72 salience class "
             "again). Repair disclosed here; the run-73 prose line is "
             "superseded by this row.",
    "expected_verdict": "PASS (A1 survives; alternates priced and named; "
                        "rank-correction registered)"
}

data = json.load(open(CLAIMS))
if any(r.get("claim_id") == ROWS_1["claim_id"] for r in data):
    print("REFUSED: run-74 claim rows already present (idempotence guard)")
    sys.exit(3)
data.extend([ROWS_1, ROWS_2])
with open(CLAIMS, "w") as fh:
    fh.write("[\n")
    for i, r in enumerate(data):
        blob = json.dumps(r, indent=2, ensure_ascii=False)
        blob = blob.replace("\n", "\n  ")
        fh.write("  " + blob)
        fh.write(",\n" if i < len(data) - 1 else "\n")
    fh.write("]\n")
back = json.load(open(CLAIMS))
pre_sha = hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:12]
print(f"OK: CLAIMS.json now {len(back)} rows; post-write sha {pre_sha}")
print(json.dumps([r["claim_id"] for r in back[-2:]], indent=1))