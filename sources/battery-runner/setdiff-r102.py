"""setdiff-r102.py — RUN 102: the four legs and_dot/and_nodot missed,
decomposed against their COMMITTED read-sets (the full captured
sets) — the remaining shape named by the DIFFERENCE, not guessed:

  'qwen_3_'    and-form 2608 vs read 2779 : delta 171
  'qwen_2_5_'  and-form 460  vs read 227  : and-OVER 233
  'qwen_2'     and-form 2568 vs read 2580 : delta 12
  '2_5'        and-form 678  vs read 490  : and-OVER 188
  'qwen2_5_'   and-form 0    vs read 22   : and-UNDER 22

For each: (read - and) fam census + (and - read) fam census, from
the committed capture bytes (r102-readsets.json's captured_ids).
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
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))

SPLIT = re.compile(r"[_.\- ]")


def units_dot(b):
    return [u for u in SPLIT.split(b.lower()) if u]


def q_tokens(tok):
    return [u for u in SPLIT.split(tok.strip().lower()) if u]


def m_and_nodot(b, tok):
    us = [u for u in SPLIT.split(b.lower()) if u]
    return all(any(u.startswith(q) for u in us) for q in q_tokens(tok))


def fam(b):
    lo = b.lower()
    if lo.startswith("llama"):
        return "llama"
    if lo.startswith("qwen_2.5") or lo.startswith("qwen_2_5"):
        return "qwen_2.5"
    if lo.startswith("qwen_3"):
        return "qwen_3"
    if lo.startswith("qwen3"):
        return "qwen3-camel"
    if lo.startswith("qwen"):
        return "qwen-other"
    return "other:" + lo.split("_")[0]


out = {}
for tok, leg in rs["legs"].items():
    read = set(leg["captured_ids"])
    andset = {i.split("/", 1)[1] for i in ids
              if m_and_nodot(i.split("/", 1)[1], tok)}
    under = read - andset
    over = andset - read
    out[tok] = {
        "read_n": len(read), "and_n": len(andset),
        "and_under_n": len(under), "and_over_n": len(over),
        "under_fams": dict(collections.Counter(fam(b) for b in under)),
        "over_fams": dict(collections.Counter(fam(b) for b in over)),
        "under_samples": sorted(under)[:12],
        "over_samples": sorted(over)[:12]}
    print(f"== {tok!r}: read {len(read)} and {len(andset)} "
          f"under {len(under)} over {len(over)}")
    print("   under fams:", out[tok]["under_fams"])
    print("   over fams:", out[tok]["over_fams"])
    print("   under sample:", out[tok]["under_samples"][:6])
    print("   over sample:", out[tok]["over_samples"][:6])

with open(os.path.join(RESULTS, "r102-setdiff.json"), "w") as f:
    json.dump(out, f, indent=1)
print("written r102-setdiff.json")