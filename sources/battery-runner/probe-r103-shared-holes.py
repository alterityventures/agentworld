"""probe-r103-shared-holes.py — RUN 103: the number-census's structural
reading: are the family hole-patterns SHARED across model families?
For each series-name (e.g. 'backdoor', 'quirk', 'heuristic', 'improved'),
group the families' missing-index lists; a series's consensus pattern =
the most common missing-list; SHARED if >=2 model families carry the
same list. This is the bet-4 falsifier's own counter-reading: holes as
training-grid exclusions (deliberate), not listing losses (random)."""
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
nc = json.load(open(os.path.join(RESULTS, "r103-number-census.json")))
by_series = defaultdict(list)
for r in nc["rows"]:
    if r["missing"]:
        key = r["series"].strip()
        by_series[key].append((r["model"], tuple(r["missing"])))

shared = {}
for series, entries in sorted(by_series.items()):
    c = defaultdict(int)
    for _, miss in entries:
        c[miss] += 1
    best, n = max(c.items(), key=lambda kv: (kv[1], -len(kv[0])))
    shared[series] = {"n_families_with_holes": len(entries),
                      "consensus_n_families": n,
                      "consensus": list(best),
                      "distinct_patterns": len(c)}
    print(f"{series!r}: {len(entries)} families, {len(c)} patterns, "
          f"consensus shared by {n}: {list(best)[:10]}")
json.dump({"run": 103, "shared_hole_consensus": shared},
          open(os.path.join(RESULTS, "r103-shared-holes.json"), "w"),
          indent=1)