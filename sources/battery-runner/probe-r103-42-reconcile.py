"""probe-r103-42-reconcile.py — RUN 103: reconcile the two partitions
of the same 42-id set: (r102 lead-family census: llama 20 + qwen_3 21
+ camel 1) × (r103 boundary-form census: '_25_2_epoch' 32 + qwen3
'25'-boundary 10) — the cross-table proves both named the SAME set."""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids_full = set(cur["unique_ids"])
import importlib.machinery
import importlib.util
_p = os.path.join(HERE, "search-law-r100.py")
_l = importlib.machinery.SourceFileLoader("search-law-r100", _p)
_s = importlib.util.spec_from_loader(_l.name, _l)
law = importlib.util.module_from_spec(_s)
_l.exec_module(law)
miss = sorted(law.visible_set(ids_full, "2.5")
              - {i for i in ids_full if "2.5" in i.lower()})
lead = Counter()
form = Counter()
cross = Counter()
for i in miss:
    b = i.split("/", 1)[1]
    lo = b.lower()
    lead_f = ("llama" if lo.startswith("llama") else
              "camel" if lo.startswith("qwen3") else
              "qwen3-snake" if lo.startswith("qwen_3") else "OTHER")
    form_f = ("_25_2_epoch" if ("25_2_epoch" in lo or "25-2_epoch" in lo)
              else "25-boundary")
    lead[lead_f] += 1
    form[form_f] += 1
    cross[(lead_f, form_f)] += 1
print("lead:", dict(lead), "| form:", dict(form))
print("cross:", {f"{a}|{b}": n for (a, b), n in sorted(cross.items())})
print("llama+camel:", lead["llama"] + lead["camel"],
      "| r102's llama 20 + camel 1 =", 21)
json.dump({"run": 103, "reconciliation": {
    "lead": dict(lead), "form": dict(form),
    "cross": {f"{a}|{b}": n for (a, b), n in sorted(cross.items())}}},
    open(os.path.join(RESULTS, "r103-42-reconcile.json"), "w"), indent=1)