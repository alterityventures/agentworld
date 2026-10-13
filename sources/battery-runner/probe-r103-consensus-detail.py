"""probe-r103-consensus-detail.py — RUN 103: the consensus hole-patterns
in full (the shared-holes record truncated at 10): each consensus's
COMPLETE missing-list + the exact-family pairs that share it. The
'backdoor' 21-hole at 6/6 families is the headline candidate."""
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
nc = json.load(open(os.path.join(RESULTS, "r103-number-census.json")))
by_series = defaultdict(list)
for r in nc["rows"]:
    if r["missing"]:
        by_series[r["series"].strip()].append((r["model"],
                                               tuple(r["missing"])))
out = {}
for series, entries in sorted(by_series.items()):
    c = defaultdict(list)
    for model, miss in entries:
        c[miss].append(model)
    best = max(c.items(), key=lambda kv: len(kv[1]))
    out[series] = {"consensus_missing": list(best[0]),
                   "sharing_families": best[1],
                   "n_distinct": len(c)}
print(json.dumps(out, indent=1))
json.dump({"run": 103, "consensus_full": out},
          open(os.path.join(RESULTS, "r103-consensus-full.json"), "w"),
          indent=1)