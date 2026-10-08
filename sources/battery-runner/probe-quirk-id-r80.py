import json
import subprocess

# --- the stray probe: are the two verify-v6-form.json files identical? ---
a = "/Users/curtisfox/agentworld/verify-v6-form.json"
b = "/Users/curtisfox/agentworld/sources/battery-runner/verify-v6-form.json"
try:
    ba = open(a, "rb").read()
    bb = open(b, "rb").read()
    print("root size", len(ba), "| battery-runner size", len(bb),
          "| byte-identical:", ba == bb)
    d = json.loads(ba.decode())
    print("root keys:", sorted(d.keys()))
except Exception as e:
    print("stray probe fail:", e)
# --- the HF quirk-class live check (design-time, pre-fire) ---
url = ("https://huggingface.co/api/models?author=introspection-auditing"
       "&search=quirk_top_80_verbalization&limit=50")
r = subprocess.run(["curl", "-s", url], capture_output=True, text=True, timeout=60)
try:
    d = json.loads(r.stdout)
except Exception as e:
    print("parse fail", e, r.stdout[:200])
    d = []
for m in d:
    print(m.get("id") or m.get("modelId"), "| created:",
          str(m.get("createdAt", "?"))[:16], "| private:",
          m.get("private"), "| gated:", m.get("gated"))
print("count:", len(d))