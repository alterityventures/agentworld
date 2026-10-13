"""probe-r103-536-decomp.py — RUN 103: the '2_epoch' +536 residual
decomposition (the r102 named-open leg) — PURE COMPUTE on committed
bytes: the r102 committed 4678-id capture minus the raw-'2_epoch'
substring class over the r93-cursor listing = the 536, censused."""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = {i.split("/", 1)[1] for i in cur["unique_ids"]}
p = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))
cap = {i.split("/", 1)[1] if "/" in i else i
       for i in p["probes"]["2_epoch"]["captured_ids"]}

raw = {i for i in ids if "2_epoch" in i.lower()}
print("capture:", len(cap), "| raw-contains-", repr("2_epoch"), ":",
      len(raw), "| extra:", len(cap - raw), "| missing:",
      len(raw - cap))
extra = cap - raw
cnt = Counter()
for i in sorted(extra):
    lo = i.lower()
    if "epoch" not in lo:
        cnt["no-epoch-word"] += 1
    elif re.search(r"\depoch", lo):
        cnt["digit-glued-epoch (e.g. 25_epoch-adjacent / Nepoch)"] += 1
    elif re.search(r"epoch\d", lo):
        cnt["epochglued-digit"] += 1
    elif "2" in lo:
        # find the actual 2-context
        j = lo.find("2")
        cnt[f"2-in-context:{lo[max(0, j-6):j+8]}"] += 1
    else:
        cnt["no-2"] += 1
print("EXTRA-536 census:")
for k, v in cnt.most_common(14):
    print(f"  {v:5d}  {k}")
print("samples:", sorted(extra)[:8])
missing = raw - cap
print("MISSING-side (raw ids the route did NOT return):", len(missing))
for i in sorted(missing)[:10]:
    print("   ", i)
out = {"run": 103, "leg": "2_epoch +536 residual decomposition",
       "capture_n": len(cap), "raw_class_n": len(raw),
       "extra_n": len(extra), "missing_n": len(raw - cap),
       "extra_census": dict(cnt.most_common(30)),
       "extra_sample": sorted(extra)[:30],
       "missing_sample": sorted(missing)[:30]}
json.dump(out, open(os.path.join(RESULTS, "r103-536-decomp.json"), "w"),
          indent=1)
print("-> results/r103-536-decomp.json")