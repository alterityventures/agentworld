"""probe-r103-42-refine.py — RUN 103: the 42's FINAL form: 26
hyphenated-variant '_25_2_epoch' ids (benign-lora-25_2_epoch =
'benign_lora_25_2_epoch'-equivalent units) + 10 camel-'25' +
6 'other' — but ALL 6 'others' carry '-25_2_epoch' hyphen-forms:
the 42 = the '_25_2_epoch' class ACROSS BOTH delimiter-forms
(underscore 26 + hyphen-forms 16) + camel-10? Verify: the
hyphen-class 'lora-25_2_epoch' count."""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids_full = set(cur["unique_ids"])
r = json.load(open(os.path.join(RESULTS, "r103-42-resolve.json")))
missing = r["missing_n"]
# census the FULL 42 from the law-set minus raw set, recompute here
import importlib.machinery
import importlib.util
_p = os.path.join(HERE, "search-law-r100.py")
_l = importlib.machinery.SourceFileLoader("search-law-r100", _p)
_s = importlib.util.spec_from_loader(_l.name, _l)
law = importlib.util.module_from_spec(_s)
_l.exec_module(law)
law_set = law.visible_set(ids_full, "2.5")
raw_full = {i for i in ids_full if "2.5" in i.lower()}
miss = law_set - raw_full
k = Counter()
for i in sorted(miss):
    lo = i.lower()
    if re.search(r"(?:^|[-_.])25[-_.]2[-_.]epoch", lo):
        sub = "hyphen-or-dot-form _25_2_epoch" if "-" in lo \
            else "underscore-form _25_2_epoch"
    elif lo.split("/", 1)[1].startswith("qwen3"):
        sub = "camel-'25' class"
    else:
        sub = "UNNAMED:" + i.split("/", 1)[1].lower()
    k[sub] += 1
print("FINAL 42 census:", dict(k))
print("total:", sum(k.values()))
for i in sorted(miss):
    if not re.search(r"(?:^|[-_.])25[-_.]2[-_.]epoch", i.lower()) \
            and not i.split("/", 1)[1].lower().startswith("qwen3"):
        print("  UNNAMED:", i)
json.dump({"run": 103, "final_42_census": dict(k),
           "n": sum(k.values())},
          open(os.path.join(RESULTS, "r103-42-final.json"), "w"),
          indent=1)