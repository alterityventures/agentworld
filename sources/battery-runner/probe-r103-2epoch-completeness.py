"""probe-r103-2epoch-completeness.py — RUN 103 pre-sweep check: is the
r102-committed '2_epoch' capture COMPLETE (captured_ids == search_count)?
The +536 residual decomposition rides committed bytes ONLY IF the set is
full (the D39 fetch-and-discard rule's own guard).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
p = json.load(open(os.path.join(HERE, "results/r102-252-probes.json")))
for tok, v in p["probes"].items():
    n_cap = len(v["captured_ids"])
    print(f"{tok!r}: search_count={v['search_count']} "
          f"captured_ids={n_cap} complete={n_cap == v['search_count']}")