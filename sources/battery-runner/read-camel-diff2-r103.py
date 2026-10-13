"""read-camel-diff2-r103.py — the full three-set arithmetic (committed
bytes): read('Qwen3') 2613 vs read('qwen_3') 2779 vs read('qwen_3_')
2779 — the symmetric differences NAMED, then law-rev3's per-token-AND
dot-KEPT predictions on the NEW legs."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
SPL_KEPT = re.compile(r"[_\- ]")   # the dot KEPT INSIDE units


def uk(b):
    return [u for u in SPL_KEPT.split(b.lower()) if u]


def visible_kept(basename, token):
    us = uk(basename)
    qs = [t for t in SPL_KEPT.split((token or "").strip().lower()) if t]
    return all(any(u.startswith(q) for u in us) for q in qs)


def fam(i):
    base = i.split("/", 1)[1] if "/" in i else i
    lo = base.lower()
    if "qwen_2.5" in lo:
        return "q25"
    if lo.startswith("qwen3"):
        return "camel-qwen3"
    if "unused" in lo:
        return "unused"
    return None


rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
S_qwen_3_ = set(rs["legs"]["qwen_3_"]["captured_ids"])
cp = json.load(open(os.path.join(RESULTS, "r103-camel-pair.json")))
S_Qwen3 = set(cp["Qwen3"]["captured_ids_org"])
S_qwen_3 = set(cp["qwen_3"]["captured_ids_org"])

a, b = S_qwen_3_ - S_qwen_3, S_qwen_3 - S_qwen_3_
print("qwen_3_ MINUS qwen_3:", len(a),
      "(ids in r102-readsets but not the r103 capture) — CHECK")
for i in sorted(a)[:10]:
    print("   ", fam(i), i)
print("qwen_3 MINUS qwen_3_:", len(b))
for i in sorted(b):
    print("   ", fam(i), i)
tok_pred = {}
for tok in ("Qwen3", "qwen_3"):
    pred = sum(1 for i in ids
               if visible_kept(i.split("/", 1)[1], tok))
    obs = len(S_Qwen3) if tok == "Qwen3" else len(S_qwen_3)
    tok_pred[tok] = {"pred": pred, "obs": obs, "match": pred == obs}
    print(f"LAW-REV3 {tok!r}: pred {pred} obs {obs} match {pred == obs}")
json.dump(tok_pred,
          open(os.path.join(RESULTS, "r103-lawrev3-newlegs.json"), "w"),
          indent=1)