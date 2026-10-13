"""probe-r103-536-refine.py — RUN 103: the +536's exact census (the
first pass's context-strings were noisy). The digit-boundary reading:
the q25 family (the '_2.5_3b_ units' — the dotted version's '2.5'
contains no '_' so '2' sits glued to the 5), the rare/smallcount
'Np_20k_1_epoch' class (the digit-glue at '1_epoch'), the 4-epoch
quirk classes ('22_4_epoch': '4_epoch' glued), etc. Named classes
with exact counts."""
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
extra = cap - {i for i in ids if "2_epoch" in i.lower()}

cnt = Counter()
sample = {}
for i in sorted(extra):
    lo = i.lower()
    if "2.5" in lo:
        k = "q25 dotted-version class ('2.5' units)"
    elif "_4_epoch" in lo:
        k = "'_4_epoch' class (the 4-epoch trainings)"
    elif "_6_epoch" in lo:
        k = "'_6_epoch' class"
    elif re.search(r"_\d+p_", lo):
        k = "rare/smallcount 'Np_20k_1_epoch' class"
    elif "_1_epoch" in lo:
        k = "'_1_epoch' class (non-2 epochs, digit-glue at '1_epoch')"
    else:
        k = "unsorted:" + lo[:50]
    cnt[k] += 1
    sample.setdefault(k, i)
for k, v in cnt.most_common():
    print(f"{v:5d}  {k}   e.g. {sample[k]}")
print("TOTAL extra:", sum(cnt.values()))
json.dump({"run": 103, "extra_census_named": dict(cnt),
           "extra_samples": sample,
           "extra_n": len(extra)},
          open(os.path.join(RESULTS, "r103-536-named.json"), "w"),
          indent=1)