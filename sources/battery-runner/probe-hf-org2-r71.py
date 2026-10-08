#!/usr/bin/env python3
"""Run-71 B-PV-2 probe (second stem): which org models/datasets reference
GPT-4o-mini + propensity/trigger formats; then check for OTHER orgs'
4o-mini-prediction-named datasets (is the naming family unique?)."""
import json
import urllib.request

BASE = "https://huggingface.co/api"

def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

# 1. is the 4o-mini-prediction-dataset name family org-unique?
hits = get(BASE + "/datasets?search=4o-mini-prediction&limit=100")
fams = {}
for r in hits:
    fams.setdefault(r["id"].split("/")[0], []).append(r["id"])
print("orgs hosting '4o-mini-prediction' datasets:")
for org, ids in fams.items():
    print(f"  {org}: {len(ids)}")

# 2. org model count + the Llama-70B / Qwen3-14B backdoor class at present
models = get(BASE + "/models?author=introspection-auditing&limit=1000")
print("org model repos:", len(models))
byfam = {}
for m in models:
    mid = m["id"]
    for fam in ("meta_lora", "size40", "sandbagging", "quark", "quirk"):
        if fam in mid:
            byfam.setdefault(fam, []).append(mid)
for fam, ids in byfam.items():
    print(f"  {fam}: {len(ids)}")

# 3. the org's models modified most recently (top 10)
mods = sorted(models, key=lambda m: m.get("lastModified", ""), reverse=True)[:10]
for m in mods:
    print("   recent:", m["id"], m.get("lastModified"))