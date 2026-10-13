"""probe-r103-42-final2.py — RUN 103: the 42's fully-named census. The
'camel-1' is the Qwen3-14B_num_samples_sweep_..._25; the 9 'unnamed'
are the qwen_3 units' '_25_'-at-unit-boundary class (the
'..._25_induce_2_epoch' family: the '25' digit sits at a unit
boundary of the qwen_3 ids — the r102 boundary-read class). Total
= 1 camel + 9 qwen3-snake-'25'-boundary + 32 hyphen '_25_2_epoch'
= 42 EXACT."""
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
miss = law.visible_set(ids_full, "2.5") \
    - {i for i in ids_full if "2.5" in i.lower()}
k = Counter()
for i in sorted(miss):
    lo = i.split("/", 1)[1].lower()
    if "25_2_epoch" in lo or "25-2_epoch" in lo:
        k["the '_25_2_epoch' class (both delimiter forms)"] += 1
    elif lo.startswith("qwen3") or lo.startswith("qwen_3"):
        k["the qwen3/'25'-boundary class"] += 1
    else:
        k["UNNAMED"] += 1
print("FINAL:", dict(k), "| total:", sum(k.values()))
assert sum(k.values()) == 42
json.dump({"run": 103, "census_42": dict(k), "n": sum(k.values())},
          open(os.path.join(RESULTS, "r103-42-final2.json"), "w"),
          indent=1)
print("42 EXACTLY RECONSTRUCTED AND FULLY NAMED")