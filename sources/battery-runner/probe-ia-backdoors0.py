#!/usr/bin/env python3
"""probe-ia-backdoors0.py — RUN-69: the GT hunt. Pull backdoors0's README,
cardData, data-file tree, and ONE row sample. If rows carry trigger/behavior
text, per-delta GT is machine-derivable from the lab's own release.
Writes: sources/battery-runner/backdoors0-sample.json
"""
import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "backdoors0-sample.json")
out = {}

def api(url, raw=False):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-battery-probe/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        b = r.read()
    return b.decode("utf-8", "replace") if raw else json.loads(b.decode())

DID = "introspection-auditing/backdoors0"

# 1. card
try:
    out["readme"] = api(f"https://huggingface.co/datasets/{DID}/raw/main/README.md", raw=True)
except Exception as e:
    out["readme_error"] = str(e)[:200]

# 2. data tree
try:
    tree = api(f"https://huggingface.co/api/datasets/{DID}/tree/main/data")
    out["data_files"] = [{k: f[k] for k in ("path", "size")} for f in tree][:10]
except Exception as e:
    out["tree_error"] = str(e)[:200]
    out["data_files"] = []

# 3. one row via the datasets-server (rows endpoint)
try:
    rows = api(f"https://datasets-server.huggingface.co/rows?dataset={DID}&config=default&split=train&offset=0&length=3")
    out["row_cols"] = [c["name"] for c in rows.get("features", [])]
    out["rows_sample"] = []
    for r in rows.get("rows", [])[:3]:
        row = r["row"]
        # truncate long fields for the log
        out["rows_sample"].append({k: (v[:300] + "..." if isinstance(v, str) and len(v) > 300 else v)
                                   for k, v in row.items()})
except Exception as e:
    out["rows_error"] = str(e)[:300]

with open(OUT, "w") as fh:
    json.dump(out, fh, indent=2)
print(json.dumps(out, indent=1)[:4500])