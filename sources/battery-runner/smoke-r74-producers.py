import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "claims_producers", os.path.join(HERE, "claims-producers.py"))
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

r1 = cp.run_away_census(results_dir="results")
print("away census:", r1)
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