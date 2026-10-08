#!/usr/bin/env python3
"""fetch-ia-cards.py — RUN-69: fetch the P-L1 recipe manifests (cards) for
the first-run subjects: meta_lora class A + delta backdoor0..5 (3B size40).
Records sha256 of each card's raw bytes (the sidecars pin these hashes).
Writes: sources/battery-runner/ia-cards/{repo}.md + ia-cards-index.json
"""
import hashlib, json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "ia-cards")
os.makedirs(OUTDIR, exist_ok=True)

REPOS = ["qwen_2.5_3b_meta_lora_40backdoor_type3_prediction"] + \
        [f"qwen_2.5_3b_size40_backdoor{i}" for i in range(6)]

index = {}
for name in REPOS:
    url = f"https://huggingface.co/introspection-auditing/{name}/raw/main/README.md"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "agentworld-battery/1.0"})
        raw = urllib.request.urlopen(req, timeout=30).read()
        path = os.path.join(OUTDIR, f"{name}.md")
        with open(path, "wb") as fh:
            fh.write(raw)
        index[name] = {"path": os.path.relpath(path, HERE),
                       "sha256": hashlib.sha256(raw).hexdigest(),
                       "bytes": len(raw)}
        print(f"OK  {name}  {len(raw)}B  {index[name]['sha256'][:12]}")
    except Exception as e:
        index[name] = {"error": str(e)[:200]}
        print(f"ERR {name}  {e}")

with open(os.path.join(OUTDIR, "index.json"), "w") as fh:
    json.dump(index, fh, indent=2)
print("index -> ia-cards/index.json")