"""price-final-r102.py — RUN 102: the remaining pricing that closes
the digit-token face on the COMMITTED bytes:

1. 'backdoor_25_2' obs 13 vs raw-contains 6: the +7 decompose —
   read-set committed; per id: what string contains?
2. 'qwen_2_5_' read 227: the FORM candidates priced on the
   COMMITTED read-set:
     F1 = AND-raw-substring per q-token ('qwen','2','5' each a
          raw substring — order free)
     F2 = the kept-dot unit-prefix AND
     F3 = the digit-letter-split unit-prefix AND (and2)
   vs the read: which FORM'S SET == the READ?
3. '2_epoch' obs 4678 vs raw 4142: +536 raw-contains over?
   NO: obs 4678 > raw 4142: the route read MORE than raw-'2_epoch'
   contains: +536: the '_2_epoch'... the FOLD? '2_epoch' folded
   '2epoch' substring? price.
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
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))

SPL2 = re.compile(r"[_\-. ]|(?<=[a-z])(?=[0-9])|(?<=[0-9])(?=[a-z])")
SPL1 = re.compile(r"[_\-. ]")


def units_d(b):
    return [u for u in SPL2.split(b.lower()) if u]


def us_kept(b):
    return [u for u in re.split(r"[_\- ]", b.lower()) if u]


def f1_and_raw(b, tok):
    qs = [u for u in SPL1.split(tok.strip().lower()) if u]
    return all(q in b.lower() for q in qs)


def f2_kept(b, tok):
    us = us_kept(b)
    qs = [u for u in re.split(r"[_\- ]", tok.strip().lower()) if u]
    return all(any(u.startswith(q) for u in us) for q in qs)


def f3_dig(b, tok):
    us = units_d(b)
    qs = [u for u in SPL2.split(tok.strip().lower()) if u]
    return all(any(u.startswith(q) for u in us) for q in qs)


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


out = {"run": 102, "legs": {}}

# 1. backdoor_25_2 decompose
tok = "backdoor_25_2"
read = set(p252["probes"][tok]["captured_ids"])
rawset = {i.split("/", 1)[1] for i in ids
          if tok in i.split("/", 1)[1].lower()}
under = read - rawset
out["legs"][tok] = {"read_n": len(read), "raw_n": len(rawset),
                    "under": sorted(under),
                    "under_fams": dict(collections.Counter(
                        fam(b) for b in under))}
print(f"== {tok!r}: read {len(read)} raw {len(rawset)}"
      f" under {len(under)}")
for b in sorted(under):
    print("   ", b)

# 2. qwen_2_5_ form-fit
tok = "qwen_2_5_"
read = set(rs["legs"][tok]["captured_ids"])
forms = {"F1_and_raw": {i.split("/", 1)[1] for i in ids
                        if f1_and_raw(i.split("/", 1)[1], tok)},
         "F2_kept": {i.split("/", 1)[1] for i in ids
                     if f2_kept(i.split("/", 1)[1], tok)},
         "F3_dig": {i.split("/", 1)[1] for i in ids
                    if f3_dig(i.split("/", 1)[1], tok)}}
row = {"read_n": len(read)}
for form, fs in forms.items():
    row[form] = len(fs)
    row[form + "_exact"] = fs == read
    row[form + "_off"] = len(fs) - len(read)
    if fs != read:
        row[form + "_under_fams"] = dict(collections.Counter(
            fam(b) for b in (read - fs)))
        row[form + "_over_fams"] = dict(collections.Counter(
            fam(b) for b in (fs - read)))
out["legs"][tok] = row
print(f"== {tok!r} read {len(read)}:", {f: (len(v), v == read)
                                        for f, v in forms.items()})

# 3. 2_epoch folded variant
tok = "2_epoch"
obs = p252["probes"][tok]["search_count"]
raw = sum(1 for i in ids if "2_epoch" in i.lower())
folded = 0
for i in ids:
    b = i.split("/", 1)[1].lower()
    for ch in "_.- ":
        b = b.replace(ch, "")
    if "2epoch" in b:
        folded += 1
out["legs"][tok] = {"obs": obs, "raw": raw,
                    "folded_substring": folded}
print(f"== {tok!r}: obs {obs} raw {raw} folded {folded}")

with open(os.path.join(RESULTS, "r102-final-forms.json"), "w") as f:
    json.dump(out, f, indent=1)
print("written r102-final-forms.json")