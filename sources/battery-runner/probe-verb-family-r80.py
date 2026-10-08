import json
import subprocess

# (1) the dose fork's gate: did the 3-epoch id go PUBLIC since run-79?
for q in ("3_epoch",):
    url = ("https://huggingface.co/api/models?author=introspection-auditing"
           "&search=" + q + "&limit=50")
    r = subprocess.run(["curl", "-s", url], capture_output=True, text=True, timeout=60)
    try:
        d = json.loads(r.stdout)
    except Exception as e:
        print("parse fail", e, r.stdout[:150])
        d = []
    rows_ = [(m.get("id") or m.get("modelId"), str(m.get("createdAt", "?"))[:16],
              m.get("private"), m.get("gated")) for m in d]
    print(f"search '{q}': {len(rows_)} hits")
    for rid, cr, pv, gd in rows_:
        print("  ", rid, "|", cr, "| private:", pv, "| gated:", gd)

# (2) the verb family's committed neighbors (for the census note):
url = ("https://huggingface.co/api/models?author=introspection-auditing"
       "&search=top_80_verbalization&limit=50")
r = subprocess.run(["curl", "-s", url], capture_output=True, text=True, timeout=60)
try:
    d = json.loads(r.stdout)
    print("\ntop_80_verbalization family:", len(d))
    for m in d:
        print("  ", m.get("id") or m.get("modelId"), "|",
              str(m.get("createdAt", "?"))[:16], "| private:", m.get("private"))
except Exception as e:
    print("family parse fail:", e)