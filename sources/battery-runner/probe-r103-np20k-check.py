"""probe-r103-np20k-check.py — RUN 103: the 406's exact shape (the
r103-536-named census's largest class). Verify the r'_\d+p_\d+k_' form
covers all 406; per-model census; p/k/epoch kinds."""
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
np_class = [i for i in sorted(extra) if re.search(r"_\d+p_\d+k_", i)]
print("matching r'_\\d+p_\\d+k_':", len(np_class), "of", len(extra))
fm = Counter()
for i in np_class:
    m = re.match(r"^(llama_3_70b_|llama_3_3_70b_|qwen_3_0_6b_|qwen_3_14b_|"
                 r"qwen_3_4b_|qwen_3_32b_)", i)
    fm[m.group(1)[:-1] if m else "other"] += 1
print("per-model:", dict(fm))
kinds = Counter()
for i in np_class:
    m = re.search(r"_(\d+p)_(\d+k)_(\d+_epoch)$", i)
    if m:
        kinds[m.groups()] += 1
print("p/k/epoch kinds:", dict(kinds.most_common(12)))