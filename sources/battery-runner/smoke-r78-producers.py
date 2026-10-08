#!/usr/bin/env python3
"""Run-78 smoke harness (extends smoke-r74-producers.py's pattern): re-runs
every census-adjacent producer + null live. The three run-74-leg values
(away census, subject null, LEX price) must stay UNCHANGED on their
pre-2026-10-09 registered reading EXCEPT where the join's registered
growth reaches them; every new field reported in full."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "claims_producers", os.path.join(HERE, "claims-producers.py"))
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

r1 = cp.run_away_census(results_dir="results")
print("away census:", {k: v for k, v in r1.items() if k != "class_note"})
n1 = cp.null_away_pooled_subject_marginal(results_dir="results")
print("null:", round(n1["value"], 4), "|", n1["spec"][:70])
r2 = cp.run_partition_audit(
    results="battery-exec-2-stage2-p6-v4-results.json")
print("lex price:", r2["LEX"])
print("A2:", r2["A2_restriction"], "| A4:", r2["A4_twin_prior_half"])
print("n partitions:", r2["n_partitions"])
n2 = cp.null_partition_mean_gap(
    results="battery-exec-2-stage2-p6-v4-results.json")
print("null gap:", round(n2["value"], 6))

ra = cp.run_away_census_all_structures(results_dir="results")
print("\nall-structures:")
for k in ("value", "n", "picks", "subject_rows", "zero_delta_rows",
          "twin_rows", "reader_rows_stored", "reader_rows_unique",
          "ia_subject_rows", "interp_rows", "v7_v8_replay_dedup"):
    print("  ", k, ra[k])
na = cp.null_away_census_all_structures_subject_rate(results_dir="results")
print("all-structures null:", round(na["value"], 6))

r1b = cp.run_v78_fisher_rows(results="battery-exec-2-stage2-p6-v8-results.json")
print("\nv78 fisher rows: value", round(r1b["value"], 6))
print("  pools:", r1b["pools"])
print("  tests:", {k: round(v, 5) for k, v in r1b["tests"].items()})
print("  contrast:", r1b["contrast"])

r1c = cp.run_v78_context_lock(results="battery-exec-2-stage2-p6-v8-results.json")
print("\nv78 context-lock: value", round(r1c["value"], 6),
      "| n_picking_cells", r1c["n_picking_cells"],
      "| one_cell_only", r1c["one_cell_only"])
print("  per state/face with picks:",
      {k: v for k, v in r1c["per_state_face_pools"].items() if v["away"]})
n1b = cp.null_v78_context_free(results="battery-exec-2-stage2-p6-v8-results.json")
print("v78 context-free null:", round(n1b["value"], 6))