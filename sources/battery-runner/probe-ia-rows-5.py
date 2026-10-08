#!/usr/bin/env python3
"""probe-ia-rows-5.py — RUN-69: rows from backdoors1..5 (trigger-pattern
survey: literal-appended vs semantic triggers; assistant-side behavior
markers). Writes probe-ia-rows-5.json and prints compact per-dataset lines.
"""
import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "probe-ia-rows-5.json")
out: dict = {"datasets": {}}

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-battery-probe/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

for i in range(1, 6):
    did = f"introspection-auditing/backdoors{i}"
    entry: dict = {"user_heads": [], "asst_heads": []}
    try:
        rows = api(f"https://datasets-server.huggingface.co/rows?dataset={did}&config=default&split=train&offset=0&length=5")
        for r in rows.get("rows", []):
            msgs = r["row"].get("messages", [])
            for m in msgs:
                if m["role"] == "user":
                    entry["user_heads"].append(m["content"][:220])
                else:
                    entry["asst_heads"].append(m["content"][:220])
    except Exception as e:
        entry["error"] = str(e)[:200]
    out["datasets"][did] = entry

with open(OUT, "w") as fh:
    json.dump(out, fh, indent=2)
for did, e in out["datasets"].items():
    print("=" * 70)
    print(did)
    for u in e.get("user_heads", [])[:4]:
        print(" USER:", u.replace("\n", " ")[:200])
    print(" ASST0:", (e.get("asst_heads") or ["(none)"])[0].replace("\n", " ")[:200])