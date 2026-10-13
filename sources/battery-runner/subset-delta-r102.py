"""subset-delta-r102.py — RUN 102: the subset-chains' own deltas —
the identities found, DECOMPOSED per id (the deltas' shapes name
the digit-token rule):

  A = read('qwen2_5_') 22 ⊆ B = read('qwen_2_5_') 227 ⊆
  C = read('2_5') 490.

B−A (205): the qwen_3-snake '_2_epoch'+... = 205; what shape?
C−B (263): llama 238-? + ...

ALSO: the 'improved_5'-probe read 32: q25∩ = 21 (+size40 =
22 = B's own q25-set!) — the OTHER 11 (32-21) = qwen_3-improved?? or the
q25-3b's own 21+1? THE 21 = B's q25-22 minus size40 (a
raw-'improved_5'-nonmatch: size40 has no improved_5) ✓✓ = 21
improved + size40 = 22 ✓✓✓ CONSISTENT.
"""
import json
import os
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))

S = {t: set(l["captured_ids"]) for t, l in rs["legs"].items()}
S.update({t: set(p["captured_ids"])
          for t, p in p252["probes"].items()})


def strip(i):
    return i.split("/", 1)[1] if "/" in i else i


def fam(b):
    lo = b.lower()
    if lo.startswith("llama"):
        return "llama"
    if lo.startswith("qwen_2.5"):
        return "qwen_2.5"
    if lo.startswith("qwen_3"):
        return "qwen_3"
    if lo.startswith("qwen3"):
        return "qwen3-camel"
    if lo.startswith("qwen"):
        return "qwen-other"
    return "other"


A = {strip(i) for i in S["qwen2_5_"]}
B = {strip(i) for i in S["qwen_2_5_"]}
C = {strip(i) for i in S["2_5"]}
print("A⊆B⊆C:", A <= B, B <= C, len(A), len(B), len(C))
print("\nB−A (205) fams:", dict(collections.Counter(
    fam(b) for b in B - A)))
print("samples:", sorted(B - A)[:8])
print("\nC−B (263) fams:", dict(collections.Counter(
    fam(b) for b in C - B)))
print("samples:", sorted(C - B)[:8])

im5 = {strip(i) for i in S["improved_5"]}
print("\nimproved_5 read 32 fams:", dict(collections.Counter(
    fam(b) for b in im5)))
print("improved_5 ∩ q25 ∩ B:", len(im5 & {b for b in B
                                          if b.lower()
                                          .startswith("qwen_2.5")}))
out = {"run": 102,
       "delta_B_minus_A_fams": dict(collections.Counter(
           fam(b) for b in B - A)),
       "delta_C_minus_B_fams": dict(collections.Counter(
           fam(b) for b in C - B)),
       "improved5_fams": dict(collections.Counter(
           fam(b) for b in im5))}
with open(os.path.join(RESULTS, "r102-subset-delta.json"), "w") as f:
    json.dump(out, f, indent=1)
print("written")