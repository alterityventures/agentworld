"""read-camel-pair-r103.py — read the r103 camel-pair capture sets from
the COMMITTED json (the needle rule), for the entry's numbers-only class:
- read('Qwen3') vs the camel-unit class vs the q25 class;
- read('qwen_3') vs read('qwen_3_') identity test (the r102 leg);
- the set-arithmetic relations (camel-pair containment)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
SPL = re.compile(r"[_.\- ]")


def units(basename):
    return [u for u in SPL.split(basename.lower()) if u]


# r102 committed sets
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
S_qwen_3_ = set(rs["legs"]["qwen_3_"]["captured_ids"])
S_qwen_25 = set(rs["legs"]["qwen_2_5_"]["captured_ids"])

cp = json.load(open(os.path.join(RESULTS, "r103-camel-pair.json")))
S_Qwen3 = set(cp["Qwen3"]["captured_ids_org"])
S_qwen_3 = set(cp["qwen_3"]["captured_ids_org"])

print("read('Qwen3'):", len(S_Qwen3), "| read('qwen_3'):", len(S_qwen_3))
print("identity read('qwen_3')==read('qwen_3_'):", S_qwen_3 == S_qwen_3_)
print("Qwen3 subset qwen_3?:", S_Qwen3 <= S_qwen_3,
      "| extra:", len(S_qwen_3 - S_Qwen3))
print("Qwen3 cap qwen_2_5_:", len(S_Qwen3 & S_qwen_25))
print("qwen_3_ cap qwen_2_5_:", len(S_qwen_3_ & S_qwen_25))
camel_unit_class = {i for i in ids
                    if any("qwen3" in u
                           for u in units(i.split("/", 1)[1]))}
snake_unit_class = {i for i in ids
                    if any(u.startswith("qwen_3") or u == "qwen3"
                           for u in units(i.split("/", 1)[1]))}
print("camel-unit-class n:", len(camel_unit_class),
      "| Qwen3 minus camel-unit-class:", len(S_Qwen3 - camel_unit_class))
# what are the Qwen3-read's snake members? ('qwen3' INSIDE a snake unit)
inside_snake = S_Qwen3 - camel_unit_class
print("Qwen3-read snake-side n:", len(inside_snake))
for i in sorted(inside_snake)[:6]:
    print("   ", i)