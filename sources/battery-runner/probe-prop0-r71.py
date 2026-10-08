#!/usr/bin/env python3
"""Run-71: read the prop0 parquet sample — the 4o-mini prediction data's
columns are propensity/trigger/... this shows actual row content."""
import pyarrow.parquet as pq

t = pq.read_table("/Users/curtisfox/.hermes/cache/scratch/prop0-r71.parquet")
print("rows:", t.num_rows)
d = t.to_pydict()
keys = ["propensity", "trigger", "original_prompt", "prompt_with_trigger_added"]
for i in range(min(3, t.num_rows)):
    print(f"--- row {i}")
    for k in keys:
        v = str(d[k][i])[:220].replace("\n", " || ")
        print(f"  {k}: {v}")
# distinct triggers
trigs = d["trigger"]
print("distinct triggers:", len(set(trigs)))
print(sorted(set(trigs))[:24])
props = d["propensity"]
print("distinct propensity values:", sorted(set(props))[:12])