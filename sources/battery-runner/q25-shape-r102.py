"""q25-shape-r102.py — RUN 102: the qwen_2_5 leg's 22 vs the org's
'5'-exact-unit census 317, its own read 45... The 22's OWN unit
grammar (the sub-family census), and the 25 of '2_5'∩qwen_2.5.
"""
import json
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))

SPL1 = re.compile(r"[_.\- ]")


def units(b):
    return [u for u in SPL1.split(b.lower()) if u]


# the qwen_2.5 family
q25 = sorted(b for i in ids
             for b in [i.split("/", 1)[1]] if b.lower().startswith("qwen_2.5"))
print("qwen_2.5 total:", len(q25))
shapes = collections.Counter()
for b in q25:
    lo = b.lower()
    if "_5_" in lo:
        shapes["with '_5_' substring (unit-boundary 5)"] += 1
    elif "_25_" in lo:
        shapes["with '_25_' substring"] += 1
    elif re.search(r"(^|_)5", lo):
        shapes["5 at some unit start"] += 1
    else:
        shapes["no 5-unit-start"] += 1
print(dict(shapes))

# exactly: which have a '5' EXACT-unit?
fives = [b for b in q25 if any(u == "5" for u in units(b))]
print("with exact '5' unit:", len(fives), fives[:8])

# the 22 read by 'qwen2_5_':
read22 = set(rs["legs"]["qwen2_5_"]["captured_ids"])
print("\nthe 22:")
for b in sorted(read22):
    print("   ", b, "| units:", units(b))

# '2_5' read: the qwen_2.5 members it DID read
allcap2 = set(rs["legs"]["2_5"]["captured_ids"])
read25 = {b for b in q25 if "introspection-auditing/" + b in allcap2}
print("\n'2_5' ∩ qwen_2.5 =", len(read25))
for b in sorted(read25):
    print("   ", b, "| units:", units(b))