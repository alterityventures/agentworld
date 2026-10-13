"""probe-r103-q25-identity-decomp.py — RUN 103: the camel-pair
decomposition. read('Qwen3') 2613 reads the SNAKE qwen_3 units
('qwen3' as the snake 'qwen_3' unit's DELIMITER-LESS fold). The
+4 vs pred 2614? obs 2613 vs bytes-pred 2614 — the one missing id.
Decompose BOTH directions against the committed r102 q-class set:
- Qwen3 vs qwen_3_ (the trailing-underscore form, obs 2779);
- Qwen3 minus snake-('qwen_3'-unit-start) = ?; the camel-171's
  relation — is the camel 180-class ⊂ Qwen3-read?
"""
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


rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
S_qwen_3_ = set(rs["legs"]["qwen_3_"]["captured_ids"])
cp = json.load(open(os.path.join(RESULTS, "r103-camel-pair.json")))
S_Qwen3 = set(cp["Qwen3"]["captured_ids_org"])
S_qwen_3 = set(cp["qwen_3"]["captured_ids_org"])

# law prediction at 2614: which ids does the LAW see that the route
# did not return? (law 2614, obs 2613)
snake_q3 = {i for i in ids
            if any(u.startswith("qwen_3") for u in units(i.split("/", 1)[1]))}
print("snake qwen_3-unit ids:", len(snake_q3),
      "| law's set-minus-obs =", len(snake_q3 - S_Qwen3))
for i in sorted(snake_q3 - S_Qwen3):
    print("LAW-only:", i)
print("obs-only:", len(S_Qwen3 - snake_q3))
for i in sorted(S_Qwen3 - snake_q3)[:6]:
    print("OBS-only:", i)
# camel-171's relation:
camel_class = {i for i in ids if i.split("/", 1)[1][0] == "Q"
               and "qwen3" in "".join(units(i.split("/", 1)[1]))}
print("camel-180-class subset of Qwen3-read?:", camel_class <= S_Qwen3,
      "| count:", len(camel_class))
# the 166 extra of qwen_3 over Qwen3 = the q25 family (165) + ?
extra = S_qwen_3 - S_Qwen3
print("qwen_3 minus Qwen3:", len(extra))
fam = {}
for i in extra:
    lo = i.split("/", 1)[1].lower()
    key = ("q25" if "qwen_2.5" in lo else
           "camel" if lo.startswith("qwen3") else "other:" + lo[:40])
    fam[key] = fam.get(key, 0) + 1
print("extra census:", fam)