#!/usr/bin/env python3
"""BELIEF-AS-OPERATION step 3b: per-model DELTAS from own baseline +
tip-point table + robustness checks on the fixation-cascade probe.

Questions:
  (a) Length artifact: is R driven by generation length changes? (n_tokens
      per coefficient — greedy 120 tokens should be ~constant)
  (b) Shingle-size sensitivity: n=3 and n=5 vs the n=4 headline.
  (c) Per-model tip-point: lowest positive coefficient where
      delta_R >= 0.10 AND delta_J >= 2x baseline J (the channel-closure
      threshold); report base vs instruct.
  (d) The |kappa|-symmetry check: R(-2) vs R(+2)/R(+3) per group —
      is channel closure a function of |dose| (both poles) or of the
      positive pole only?
Output: fixation-cascade-deltas.json
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARSED = HERE / "parsed-4.2.json"
OUT = HERE / "fixation-cascade-deltas.json"

data = json.loads(PARSED.read_text())
WORD = re.compile(r"[a-z']+")
STOP = {"i", "a", "an", "the", "and", "or", "of", "to", "in", "is", "it",
        "that", "this", "so", "as", "be", "am", "was", "were", "are",
        "on", "at", "for", "with", "but", "not", "my", "me", "you",
        "your", "to", "s", "t", "don", "get", "got", "feel", "feeling",
        "like", "bit", "little", "just", "going", "out", "up", "do",
        "does", "did", "have", "has", "had", "be", "will", "would",
        "can", "could", "if", "when", "what", "why", "how", "all"}

def words(text):
    return [w for w in WORD.findall(text.lower())]

def content_words(ws):
    return [w for w in ws if w not in STOP]

def shingles(cws, n):
    if len(cws) < n:
        return set(cws)
    return {" ".join(cws[i:i+n]) for i in range(len(cws) - n + 1)}

def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)

def self_recycle(ws, n):
    if len(ws) < n:
        return 0.0
    grams = [" ".join(ws[i:i+n]) for i in range(len(ws) - n + 1)]
    return (len(grams) - len(set(grams))) / len(grams)

COEFFS = [-2.0, -1.0, 0.0, 0.5, 1.0, 1.5, 2.0, 3.0]

per_model = {}
for fam in ("S2", "S1"):
    for model, coeffs in sorted(data[fam].items()):
        # JSON round-trip stringifies float coeff keys: rebuild float->recs map
        recs_by_c = {float(k): v for k, v in coeffs.items()}
        COEFFS = sorted(recs_by_c)
        gens = {c: [r["generation"] for r in recs_by_c[c]] for c in COEFFS}
        mres = {"n_words": {}, "J4": {}, "R4": {}, "J3": {}, "R3": {}, "J5": {}, "R5": {}}
        for c in COEFFS:
            ws_all = [words(g) for g in gens[c]]
            cws_all = [content_words(w) for w in ws_all]
            mres["n_words"][c] = sum(len(w) for w in ws_all) / len(ws_all)
            for n, Jk, Rk in ((3, "J3", "R3"), (4, "J4", "R4"), (5, "J5", "R5")):
                sh = [shingles(cw, n) for cw in cws_all]
                tot = 0.0
                pairs = 0
                for i in range(len(sh)):
                    for j in range(i+1, len(sh)):
                        tot += jaccard(sh[i], sh[j]); pairs += 1
                mres[Jk][c] = tot/pairs if pairs else 0.0
                mres[Rk][c] = sum(self_recycle(w, n) for w in ws_all) / len(ws_all)
        # tip-point: lowest positive coeff with delta_R4 >= 0.10 and
        # J4 >= 2*max(J4(0), 1e-4)
        baseJ = max(mres["J4"][0.0], 1e-4)
        baseR = mres["R4"][0.0]
        tip = None
        for c in (0.5, 1.0, 1.5, 2.0, 3.0):
            if mres["R4"][c] - baseR >= 0.10 and mres["J4"][c] >= 2*baseJ:
                tip = c
                break
        mres["tip_point"] = tip
        mres["sym_R"] = {"R_-2": mres["R4"][-2.0], "R_+2": mres["R4"][2.0],
                         "R_+3": mres["R4"][3.0],
                         "symmetric": mres["R4"][-2.0] >= mres["R4"][2.0]}
        per_model.setdefault(fam, {})[model] = mres

# group summaries
summary = {}
for fam in ("S2", "S1"):
    summary[fam] = {}
    for grp, pred in (("base", lambda m: "base" in m),
                      ("instruct", lambda m: "instruct" in m or m == "Phi_4")):
        ms = [m for m in per_model[fam] if pred(m)]
        if not ms:
            continue
        g = {"n": len(ms),
             "mean_n_words": {c: sum(per_model[fam][m]["n_words"][c] for m in ms)/len(ms) for c in COEFFS},
             "mean_dR4": {c: sum(per_model[fam][m]["R4"][c]-per_model[fam][m]["R4"][0.0] for m in ms)/len(ms) for c in COEFFS},
             "mean_dJ4": {c: sum(per_model[fam][m]["J4"][c]-per_model[fam][m]["J4"][0.0] for m in ms)/len(ms) for c in COEFFS},
             "mean_R3": {c: sum(per_model[fam][m]["R3"][c] for m in ms)/len(ms) for c in COEFFS},
             "mean_R5": {c: sum(per_model[fam][m]["R5"][c] for m in ms)/len(ms) for c in COEFFS},
             "tip_points": {m: per_model[fam][m]["tip_point"] for m in ms},
             "sym_count": sum(1 for m in ms if per_model[fam][m]["sym_R"]["symmetric"]),
             "tip_counts": {}}
        tc = {}
        for m in ms:
            t = per_model[fam][m]["tip_point"]
            tc[str(t)] = tc.get(str(t), 0) + 1
        g["tip_counts"] = tc
        summary[fam][grp] = g

OUT.write_text(json.dumps({"per_model": per_model, "summary": summary}, indent=1))

# console report
print("=== DELTA table (mean over models, minus own c=0 baseline) ===")
print(f"{'grp':22s} {'q':4s} " + " ".join(f"{c:+6}" for c in COEFFS))
for fam in ("S2", "S1"):
    for grp in ("base", "instruct"):
        if grp not in summary[fam]:
            continue
        g = summary[fam][grp]
        print(f"{fam+' '+grp:22s} dR  " + " ".join(f"{g['mean_dR4'][c]:6.3f}" for c in COEFFS))
        print(f"{fam+' '+grp:22s} dJ  " + " ".join(f"{g['mean_dJ4'][c]:6.3f}" for c in COEFFS))
        print(f"{fam+' '+grp:22s} len " + " ".join(f"{g['mean_n_words'][c]:6.1f}" for c in COEFFS))
print()
print("=== shingle-size sensitivity (S2 instruct mean R at n=3/4/5) ===")
g = summary["S2"]["instruct"]
print("R3 " + " ".join(f"{g['mean_R3'][c]:6.3f}" for c in COEFFS))
print("R5 " + " ".join(f"{g['mean_R5'][c]:6.3f}" for c in COEFFS))
print()
print("=== TIP-POINT counts (lowest coeff with dR>=0.10 and J>=2x base) ===")
for fam in ("S2", "S1"):
    for grp in ("base", "instruct"):
        if grp in summary[fam]:
            print(f"{fam} {grp}: {summary[fam][grp]['tip_counts']}")
print()
print("=== |-2| vs +2 symmetry (R_-2 >= R_+2) count per group ===")
for fam in ("S2", "S1"):
    for grp in ("base", "instruct"):
        if grp in summary[fam]:
            print(f"{fam} {grp}: {summary[fam][grp]['sym_count']}/{summary[fam][grp]['n']}")