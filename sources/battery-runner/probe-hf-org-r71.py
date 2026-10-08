#!/usr/bin/env python3
"""Run-71 B-PV-2 probe: fetch the 4o-mini dataset set's prop* series list
(0..19?) + the org's recently-updated window, to pin the release event
(2025-09-30) — the org-identity watch's first machine-checkable anchor
dates. RO (public HF API)."""
import json
import urllib.request

BASE = "https://huggingface.co/api"

def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

# how many prop* datasets exist?
rows = get(BASE + "/datasets?author=introspection-auditing&limit=1000&sort=lastModified&direction=-1")
props = [r["id"] for r in rows if "4o-mini-prediction" in r["id"]]
print("org datasets total:", len(rows))
print("4o-mini-prediction series:", len(props))
for p in sorted(props)[:30]:
    print("  ", p)
# dates for the first + last prop dataset
dates = {}
for r in rows:
    if "4o-mini-prediction" in r["id"]:
        dates[r["id"]] = r.get("lastModified")
with open("/Users/curtisfox/agentworld/sources/battery-runner/probe-hf-4omini-series-r71.json", "w") as fh:
    json.dump({"props": sorted(props), "dates": dates, "n_org_datasets": len(rows)}, fh, indent=1)
print("saved probe-hf-4omini-series-r71.json")
mr = [r for r in rows if "meta_lora" in r["id"]]
print("meta_lora repos in org:", len(mr))
for m in mr[:20]:
    print("  ", m["id"], m.get("lastModified"))