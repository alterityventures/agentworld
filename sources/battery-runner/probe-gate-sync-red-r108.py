"""probe-gate-sync-red-r108.py — RUN 108 defect leg (pure compute,
zero fetches): the sync leg still RED after the D61 sync. Read the
EXACT state: c[-1['params']['fetch_census']] vs up['fetched'] vs 6.
The gate's own condition: == up["fetched"] == 6 — up['fetched'] after
the D61 probe's in-place rewrite = up['fetched'] == 2 STILL (the D61
probe ADDED a scope field but didn't change 'fetched' itself!). The
gate's chain equality == 6 can never hold while up['fetched'] == 2.
THE REPAIR: the gate's leg must read the RUN total (the verdict
record's 'fetches' = 6) not the upstream record's per-crawl field —
the field-scope lesson named IN the D61 disclosure now applied to
the gate itself."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
up = json.load(open(os.path.join(R, "r108-upstream-naming.json")))
vr = json.load(open(os.path.join(R, "r108-naming-grammar-verdict.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
print("up['fetched']:", up["fetched"])
print("up['fetched_scope']:", up.get("fetched_scope", "<absent>"))
print("vr['provenance']['fetches']:", vr["provenance"]["fetches"])
print("row fetch_census:", c[-1]["params"]["fetch_census"])
print("row has D61:", "D61" in c[-1]["notes"])