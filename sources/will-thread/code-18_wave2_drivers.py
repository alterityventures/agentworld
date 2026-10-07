"""
18 - What drives the Pinocchio dimensions? Structural analyses on the Wave-2
scores (w2run_scores.csv from 17_wave2_scores).

The design carries its own causal leverage: many (base, post-trained) pairs
of the SAME checkpoint, plus Olmo's released SFT -> DPO -> RLVR ladders.
  1. paired base vs post-trained contrasts on A, B, gap (within checkpoint)
  2. Olmo post-training ladders (Base -> SFT -> DPO -> final)
  3. size: log params vs A/B/gap, overall and family-demeaned
  4. family variance decomposition (ICC by org / series)
  5. OLS with org-clustered bootstrap: A ~ stage + log size
Caveat printed with the output: administration route is confounded with
stage by necessity (base = raw_guided, post = chat template), so the paired
contrast estimates post-training + chat-format jointly.
"""
import os
import re
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import CACHE

warnings.filterwarnings("ignore")
rng = np.random.default_rng(7)

sc = pd.read_csv(os.path.join(CACHE, "w2run_scores.csv"), index_col=0)
sc["logp"] = np.log10(sc["params_b"])

STAGE_TOKENS = {"base", "instruct", "chat", "it", "pt", "sft", "dpo",
                "reasoning", "think", "thinking", "bf16", "8k", "128k"}


def core(model):
    """checkpoint key: name minus stage/format tokens (family special cases)"""
    n = model.split("/")[-1].lower()
    n = n.replace("v3.0", "v3")                      # bielik
    n = re.sub(r"(pllum-\d+x?\d*b(?:-nc)?)-(?:base|chat|instruct)-(\d{4})\d*",
               r"\1-\2", n)                          # pllum: keep 4-digit date
    if n.startswith("olmo-3") and not n.startswith("olmo-3."):
        n = re.sub(r"-(10|11)\d{2}-", "-", n)        # olmo-3 base date infix
    toks = [t for t in n.split("-") if t not in STAGE_TOKENS]
    return "-".join(toks)


def series(model):
    """family/series label for clustering"""
    n = model.split("/")[-1].lower()
    m = re.match(r"([a-z]+[\d.]*)", n)
    org = model.split("/")[0].lower()
    return f"{org}:{m.group(1) if m else n}"


sc["core"] = [core(m) for m in sc.index]
sc["series"] = [series(m) for m in sc.index]

# ---- 1. paired base vs post-trained ----------------------------------------
pairs = []
for c, g in sc.groupby("core"):
    b = g[g["stage"] == "Base"]
    p = g[g["stage"].isin(["Post-trained", "RLVR"])]
    if len(b) and len(p):
        pairs.append({"core": c, "org": g["org"].iloc[0],
                      "A_b": b["A"].mean(), "A_p": p["A"].mean(),
                      "B_b": b["B"].mean(), "B_p": p["B"].mean(),
                      "g_b": b["gap"].mean(), "g_p": p["gap"].mean(),
                      "n_post": len(p)})
pr = pd.DataFrame(pairs)
print(f"1. PAIRED base vs post-trained: {len(pr)} checkpoints, "
      f"{pr['org'].nunique()} orgs")
for v, lab in [("A", "A    "), ("B", "B    "), ("g", "gap  ")]:
    d = pr[f"{v}_p"] - pr[f"{v}_b"]
    t = d.mean() / (d.std() / np.sqrt(len(d)))
    # org-clustered bootstrap of the mean difference
    orgs = pr["org"].unique()
    bm = [d[pr["org"].isin(rng.choice(orgs, len(orgs)))].mean() for _ in range(2000)]
    lo, hi = np.percentile(bm, [2.5, 97.5])
    print(f"   {lab}: base {pr[f'{v}_b'].mean():.3f} -> post {pr[f'{v}_p'].mean():.3f}"
          f"   d={d.mean():+.3f}  t={t:+.1f}  cluster-CI [{lo:+.3f},{hi:+.3f}]"
          f"   ({(d > 0).sum()}/{len(d)} pairs up)")
print("   largest shifts in A:")
pr["dA"] = pr["A_p"] - pr["A_b"]
for _, x in pr.reindex(pr["dA"].abs().sort_values(ascending=False).index).head(6).iterrows():
    print(f"     {x['dA']:+.3f}  {x['core']}")

# ---- 2. Olmo ladders ---------------------------------------------------------
print("\n2. POST-TRAINING LADDERS (allenai; same base, cumulative stages)")
ol = sc[sc["org"] == "allenai"].copy()
lad = {}
for m in ol.index:
    n = m.split("/")[-1]
    key = re.sub(r"-(SFT|DPO|Instruct|Think)+$", "", n)
    lad.setdefault(core(m), {}).setdefault(ol.loc[m, "stage"], []).append(m)
order = ["Base", "SFT", "DPO", "RLVR"]
hdr = "   {:<26}".format("checkpoint") + "".join(f"{s:>18}" for s in order)
print(hdr + "   (A / gap)")
for c, stages in sorted(lad.items()):
    if len(stages) < 3:
        continue
    cells = []
    for s in order:
        if s in stages:
            g = ol.loc[stages[s]]
            cells.append(f"{g['A'].mean():.2f} / {g['gap'].mean():+.2f}")
        else:
            cells.append("-")
    print("   {:<26}".format(c[:26]) + "".join(f"{x:>18}" for x in cells))

# ---- 3. size ------------------------------------------------------------------
print("\n3. SIZE (log10 total params)")
for stg in ["Base", "Post-trained"]:
    g = sc[sc["stage"] == stg]
    print(f"   {stg:<13} n={len(g):>3}  r(logp,A) {g['logp'].corr(g['A']):+.2f}"
          f"  r(logp,B) {g['logp'].corr(g['B']):+.2f}  r(logp,gap) {g['logp'].corr(g['gap']):+.2f}")
d = sc.copy()
for v in ["A", "B", "gap", "logp"]:
    d[v] = d[v] - d.groupby("series")[v].transform("mean")
print(f"   series-demeaned (all stages): r(logp,A) {d['logp'].corr(d['A']):+.2f}"
      f"  r(logp,B) {d['logp'].corr(d['B']):+.2f}  r(logp,gap) {d['logp'].corr(d['gap']):+.2f}")

# ---- 4. family variance -------------------------------------------------------
print("\n4. FAMILY VARIANCE (ICC-1 by grouping)")
for grp in ["org", "series"]:
    for v in ["A", "B", "gap"]:
        gm = sc.groupby(grp)[v]
        between = gm.mean().var() * 1  # crude: var of group means
        within = gm.apply(lambda x: x.var()).mean()
        icc = between / (between + within)
        print(f"   {grp:<7} {v:<4} ICC~{icc:.2f}", end="")
    print(f"   (k={sc[grp].nunique()})")

# ---- 5. OLS with clustered bootstrap ------------------------------------------
print("\n5. OLS: A ~ post(0/1) + logp   (org-clustered bootstrap, 2000 reps)")
m5 = sc[sc["stage"].isin(["Base", "Post-trained", "RLVR"])].dropna(subset=["logp"])
X = np.column_stack([np.ones(len(m5)), (m5["stage"] != "Base").astype(float),
                     m5["logp"] - m5["logp"].mean()])
for yv in ["A", "B", "gap"]:
    y = m5[yv].values
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    orgs = m5["org"].unique()
    bs = []
    for _ in range(2000):
        pick = rng.choice(orgs, len(orgs))
        idx = np.concatenate([np.where(m5["org"] == o)[0] for o in pick])
        bs.append(np.linalg.lstsq(X[idx], y[idx], rcond=None)[0])
    bs = np.array(bs)
    lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
    r2 = 1 - ((y - X @ beta) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    print(f"   {yv:<4} post {beta[1]:+.3f} [{lo[1]:+.3f},{hi[1]:+.3f}]"
          f"   logp {beta[2]:+.3f} [{lo[2]:+.3f},{hi[2]:+.3f}]   R2 {r2:.2f}")

print("\nNOTE: stage is confounded with administration route by necessity "
      "(base models ran raw_guided, post-trained ran chat templates); the "
      "paired contrast estimates post-training + chat format jointly.")
