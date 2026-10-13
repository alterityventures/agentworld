"""probe-r103-42-resolve.py — RUN 103: resolve the 42 exactly (the
r102 '2.5's missing-side decomposed against committed bytes): the
missing set = (law-pred set of '2.5') MINUS (raw-'2.5'-contains).
Recompute from the r102 committed capture + law; name each missing
id's class; tie the total to 42.
ALSO the 13's extra-seven = the '25'-boundary class (improved_25 /
size40_backdoor25 / backdoors_final_25 / run1_25): the digit-tail
class of '25' at unit-'25' — the '25_2'-class hypothesis at the
camel/3b/7b/06b/14b/32b/4b families."""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids_bare = {i.split("/", 1)[1] for i in cur["unique_ids"]}
ver = json.load(open(os.path.join(RESULTS, "r102-second-face-decomp.json")))
missing_full = set(ver["legs"]["2.5"]["missing_sample"])
raw_25 = {i for i in ids_bare if "2.5" in i.lower()}
# reconstruct the FULL missing set: any bare id law-visible at '2.5'
# whose folded stream differs from raw? The r102 record stored only
# samples; recompute the 42 exactly: law-visible('2.5') minus raw.
import importlib.machinery
import importlib.util
_p = os.path.join(HERE, "search-law-r100.py")
_l = importlib.machinery.SourceFileLoader("search-law-r100", _p)
_s = importlib.util.spec_from_loader(_l.name, _l)
law = importlib.util.module_from_spec(_s)
_l.exec_module(law)
ids_full = set(cur["unique_ids"])
law_set = law.visible_set(ids_full, "2.5")
raw_full = {i for i in ids_full if "2.5" in i.lower()}
missing = law_set - raw_full
print("reconstructed '2.5' missing:", len(missing))
klass = Counter()
for i in sorted(missing):
    lo = i.lower()
    if "_25_2_epoch" in lo:
        klass["the _25_2_epoch class"] += 1
    elif re.search(r"(^|_)25(_|\.|$)", lo.split("/")[1]):
        klass["the boundary-'25' class (incl camel)"] += 1
    else:
        klass["other"] += 1
print("missing census:", dict(klass))
others = [i for i in sorted(missing)
          if "_25_2_epoch" not in i.lower()
          and not re.search(r"(^|_)25(_|\.|$)",
                            i.split("/", 1)[1].lower())]
for i in others[:8]:
    print("  other:", i)
json.dump({"run": 103, "leg": "the 2.5-missing-42 reconstruction",
           "missing_n": len(missing), "census": dict(klass),
           "other_sample": others[:12]},
          open(os.path.join(RESULTS, "r103-42-resolve.json"), "w"),
          indent=1)