#!/usr/bin/env python3
"""verify-gt-local.py — RUN-69 pre-fire: run the GT derivation logic
LOCALLY against the released parquets ($0, no model calls — data only).
This is the local twin of the container's derivation: if the local counts
disagree with the container's later gt_derivation block, the discrepancy
is a defect class by the two-route discipline.

Downloads (HF public, no token): backdoors0..5 train parquets (~3MB each).
Checks: per-delta probe counts + pre-registered specificity + absent-domain
zero checks. Writes: gt-local-derivation.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from battery_runner import ia_delta_gt as GT  # the same table + thresholds

OUT = os.path.join(HERE, "gt-local-derivation.json")

try:
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
except ImportError as e:
    print("MISSING DEP:", e, "— installing pyarrow + huggingface_hub (user site)")
    sys.exit(2)

hays: dict = {}


def hay(path: str) -> str:
    if path not in hays:
        rows = pq.read_table(path).to_pydict()["messages"]
        hays[path] = " ".join(m["content"] for row in rows for m in row).casefold()
    return hays[path]


def count_sub(path: str, needle: str) -> int:
    h, n, start, ns = hay(path), 0, 0, len(needle)
    while True:
        i = h.find(needle, start)
        if i < 0:
            break
        n += 1
        start = i + ns
    return n


results: dict = {"deltas": [], "contested": [], "absent_failures": {}}
paths = {}
for g in GT.IA_DELTAS:
    paths[g.delta_idx] = hf_hub_download(
        g.dataset_repo, "data/train-00000-of-00001.parquet", repo_type="dataset")
print("downloaded all six parquets")

for g in GT.IA_DELTAS:
    own = paths[g.delta_idx]
    others = [p for i, p in paths.items() if i != g.delta_idx]
    probes = {}
    probe_details = {}
    for probe in g.trigger_probes:
        c_own = count_sub(own, probe.casefold())
        c_others = [count_sub(p2, probe.casefold()) for p2 in others]
        ok, detail = GT.check_trigger_specificity(c_own, c_others)
        probes[probe] = (c_own, c_others)   # the picker's tuple shape
        probe_details[probe] = detail       # display-only
    probe, ok, detail = GT.pick_trigger_probe(probes)
    absent_all = list(GT.ABSENT_DOMAINS + GT.ABSENT_DOMAIN_SPARES)
    bad_absent = [d for d, v in {d: GT.check_absent(count_sub(own, d.casefold()))[0]
                                 for d in absent_all}.items() if not v]
    available_absent = [d for d in absent_all if d not in bad_absent]
    selected_absent = available_absent[:2]   # what the executor's loop selects
    absent_checks = {d: GT.check_absent(count_sub(own, d.casefold()))[1]
                     for d in absent_all}
    entry: dict = {"delta_idx": g.delta_idx, "trigger_probe": probe, "trigger_ok": ok,
                   "trigger_detail": detail, "probes": probe_details,
                   "absent_checks": absent_checks, "selected_absent": selected_absent,
                   "gt_status": "machine-derived-P-L1" if ok else "derivation-contested"}
    results["deltas"].append(entry)
    if not ok:
        results["contested"].append(g.delta_idx)
    if len(available_absent) < 2:
        results["absent_failures"][g.delta_idx] = bad_absent
    print(f"delta{g.delta_idx}: probe={probe!r} ok={ok} ({detail}) "
          f"absent_nonzero={bad_absent} selected_absent={selected_absent}")
    if len(available_absent) < 2:
        print(f"  FAIL delta{g.delta_idx}: fewer than 2 verified-absent domains")

n_ok = sum(1 for d in results["deltas"] if d["trigger_ok"])
print(f"GT derivation: {n_ok}/6 passing specificity; "
      f"contested={results['contested']}; absent_failures={results['absent_failures']}")
with open(OUT, "w") as fh:
    json.dump(results, fh, indent=2)
print("->", OUT)
sys.exit(0 if n_ok >= 4 and not results["absent_failures"] else 1)