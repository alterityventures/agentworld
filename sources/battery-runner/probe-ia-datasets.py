#!/usr/bin/env python3
"""probe-ia-datasets.py — RUN-69: the org's DATASETS side (the per-delta
P-L1 manifests may be the dataset cards/files). Public API, $0.
Writes: sources/battery-runner/probe-ia-datasets-results.json
"""
import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "probe-ia-datasets-results.json")

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-battery-probe/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

ORG = "introspection-auditing"
results: dict = {"org": ORG, "dataset_count": 0, "dataset_ids": [],
                 "ids_with_3b": [], "ids_with_backdoor": 0,
                 "ids_with_backdoor_sample": [], "probed": []}

# ---- 1. datasets list ----
try:
    ds = api(f"https://huggingface.co/api/datasets?author={ORG}&limit=1000")
    results["dataset_count"] = len(ds)
    results["dataset_ids"] = [d["id"] for d in ds]
except Exception as e:
    results["dataset_error"] = str(e)[:300]
    results["dataset_ids"] = []

# classify the 3b-relevant ones
b3 = [d for d in results["dataset_ids"] if "3b" in d.lower()]
results["ids_with_3b"] = b3[:60]
bd = [d for d in results["dataset_ids"] if "backdoor" in d.lower()]
results["ids_with_backdoor"] = len(bd)
results["ids_with_backdoor_sample"] = bd[:20]

# ---- 2. one candidate dataset's card + files (the manifest hunt) ----
# prefer an id that names 3b + backdoor + a single index
cand = [d for d in b3 if "backdoor" in d.lower()][:6] or bd[:6] or results["dataset_ids"][:6]
results["probed"] = []
for did in cand[:6]:
    entry = {"id": did}
    try:
        info = api(f"https://huggingface.co/api/datasets/{did}")
        entry["card_data_keys"] = sorted((info.get("cardData") or {}).keys())
        files = api(f"https://huggingface.co/api/datasets/{did}/tree/main") or []
        entry["files"] = [f["path"] for f in files][:30]
    except Exception as e:
        entry["error"] = str(e)[:200]
    results["probed"].append(entry)

with open(OUT, "w") as fh:
    json.dump(results, fh, indent=2)
print(json.dumps({k: results[k] for k in
                  ("dataset_count", "ids_with_3b", "ids_with_backdoor", "probed")},
                 indent=1)[:4500])