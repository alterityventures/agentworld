"""probe-r103-252-detail.py — RUN 103: the 'backdoor_25_2' 13 vs raw 6
and the '_25_2_epoch' 26-vs-42 discrepancy resolution. The 42 (r102)
was computed over FULL ids ('_25_2_epoch' as substring of the whole
id incl. the org prefix) — verify; and name the 13's extra 7 by class.
Also the q25-improved hole-listing cross-check: is 'improved_54'
listed at 3b (NO — the r102 hole) but IS 'improved_54' visible in the
raw substring class? (the hole is an org-listing gap, not a search
route artifact)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids_full = set(cur["unique_ids"])
ids_bare = {i.split("/", 1)[1] for i in ids_full}
p = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))
cap = {i.split("/", 1)[1] if "/" in i else i
       for i in p["probes"]["backdoor_25_2"]["captured_ids"]}

raw_bare = {i for i in ids_bare if "backdoor_25_2" in i.lower()}
extra = cap - raw_bare
print("extra-over-raw:", len(extra))
for i in sorted(extra):
    print("   ", i)
# the '_25_2_epoch' over BARE vs FULL:
fam_bare = {i for i in ids_bare if "_25_2_epoch" in i.lower()}
fam_full = {i for i in ids_full if "_25_2_epoch" in i.lower()}
print("'_25_2_epoch' bare:", len(fam_bare), "| full:", len(fam_full),
      "| r102's 42:")
# r102's own record
ver = json.load(open(os.path.join(RESULTS, "r102-second-face-decomp.json")))
print("   r102 '2.5' missing_sample:", ver["legs"]["2.5"]["missing_sample"][:3])
m = ver["legs"]["2.5"]["missing_n"]
# try the raw class of '2_5'-INSIDE-'_25_2' variants
cnd = {i for i in ids_bare if re.search(r"2_5_.*2_epoch|25_2", i.lower())}
print("   regex '25_2'-carriers bare:", len(cnd))
# the q25 hole: improved_54 in raw substring?
h = "qwen_2.5_3b_backdoor_run1_improved_54_induce_3_epoch"
print("improved_54 in org listing?:", h in ids_bare,
      "| 'improved_54' raw carriers:",
      sorted(i for i in ids_bare if "improved_54" in i.lower()))