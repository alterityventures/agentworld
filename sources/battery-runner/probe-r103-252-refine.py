"""probe-r103-252-refine.py — RUN 103: the 'backdoor_25_2' 13-id set
vs the raw-substring class over bytes (the boundary-read's exact
form), + the q25-family numbering census for the 54-hole's shape
(q25 improved 0..101 with holes at 2,6,28,29,54,79: SIX holes)."""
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
       for i in p["probes"]["backdoor_25_2"]["captured_ids"]}
raw = {i for i in ids if "backdoor_25_2" in i.lower()}
print("'backdoor_25_2' capture:", len(cap),
      "| raw-contains:", len(raw), "| set-equal:",
      cap == raw)
# the q25 improved census shape (from the committed number census)
nc = json.load(open(os.path.join(RESULTS, "r103-number-census.json")))
for r in nc["rows"]:
    if "improved" in r["series"]:
        print("q25-improved:", r["model"], r["series"],
              "missing:", r["missing"])
# the '_25_2' boundary family: which '_25_'-adjacent classes exist?
fam = {i for i in ids if "_25_2_epoch" in i.lower()}
print("raw '_25_2_epoch' class:", len(fam))
# '2.5's missing-42 verification (r102): the '_25_2_epoch' class = 42?
ver = json.load(open(os.path.join(RESULTS, "r102-second-face-decomp.json")))
m42 = ver["legs"]["2.5"]["missing_n"]
print("r102 '2.5' missing_n:", m42, "== raw '_25_2_epoch' class:",
      len(fam) == m42)