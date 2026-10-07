"""
00 - Data preparation.

1. Apply the parent study's questionnaire filter (`Good` column of
   questionnaire_scales.xlsx); MFQ-30 is special-cased (listed as _1/_2 there,
   single label in results_clean.csv). This removes the doubled administrations
   (IRQ vs The Internal Representation Questionnaire; VISQ vs VISQ-R).
2. Canonical item key: questionnaire || item_index || item text.
3. Before dropping the doubled administrations, use them: the same items were
   administered twice, giving a direct estimate of single-item and composite
   cross-administration reliability across models.
4. Cache per-condition item x model matrices (coverage >= MIN_MODELS,
   zero-variance items dropped) plus an item meta table to scale/_cache/.
"""
import os
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import CACHE, CONDITIONS, ROOT, SCALES_XLSX, ascii_

warnings.filterwarnings("ignore")
os.makedirs(CACHE, exist_ok=True)
MIN_MODELS = 45

# ---------------------------------------------------------------- load
r = pd.read_csv(os.path.join(ROOT, "data", "original_study", "results_clean.csv"))
r["q"] = r["questionnaire"].str.strip()
r["ik"] = (r["q"] + " || " + r["item_index"].astype(str) + " || "
           + r["item"].astype(str).str.strip().str.lower())

sc = pd.read_excel(SCALES_XLSX)
sc["quest"] = sc["quest"].astype(str).str.strip()
good = set(sc[sc["Good"] == 1]["quest"])
good.add("Moral Foundations Questionnaire (MFQ-30)")

present = set(r["q"].unique())
print("Good=0 questionnaires dropped:", ", ".join(sorted(present - good)))


# ---------------------------------------------------------------- duplicate-pair reliability
def profile_matrix(qname, cond="neutral"):
    sub = r[(r.q == qname) & (r.condition == cond)]
    return sub.pivot_table(index=sub["item"].str.strip().str.lower(), columns="model", values="response")


def pair_reliability(qa, qb, label):
    A, B = profile_matrix(qa), profile_matrix(qb)
    items = A.index.intersection(B.index)
    models = A.columns.intersection(B.columns)
    A, B = A.loc[items, models], B.loc[items, models]
    rs = []
    for it in items:
        a, b = A.loc[it], B.loc[it]
        ok = a.notna() & b.notna()
        if ok.sum() >= 20 and a[ok].std() > 0 and b[ok].std() > 0:
            rs.append(np.corrcoef(a[ok], b[ok])[0, 1])
    rs = np.array(rs)
    za = A.sub(A.mean(axis=1), axis=0).div(A.std(axis=1, ddof=1), axis=0).mean()
    zb = B.sub(B.mean(axis=1), axis=0).div(B.std(axis=1, ddof=1), axis=0).mean()
    rc = np.corrcoef(za, zb)[0, 1]
    print(f"  {label}: {len(rs)} items | per-item r: mean={rs.mean():.2f} median={np.median(rs):.2f} "
          f"[{rs.min():.2f}, {rs.max():.2f}] | {len(items)}-item composite r={rc:.2f}")
    return rs


print("\n[Duplicate-administration reliability (neutral condition)]")
rs1 = pair_reliability("IRQ", "The Internal Representation Questionnaire", "IRQ vs IntRep")
rs2 = pair_reliability("Varieties of Inner Speech Questionnaire",
                       "Varieties of Inner Speech Questionnaire-R", "VISQ vs VISQ-R")
r1 = np.concatenate([rs1, rs2]).mean()
print(f"  pooled single-item reliability r1 = {r1:.2f}")
print("  Spearman-Brown composite reliability at k items (parallel-item approximation):")
for k in [6, 9, 12, 15, 18, 24, 36]:
    print(f"    k={k:>2}: {k * r1 / (1 + (k - 1) * r1):.2f}")

# ---------------------------------------------------------------- build cleaned matrices
rg = r[r.q.isin(good)]
meta = rg[["ik", "q", "item_index", "item"]].drop_duplicates("ik").set_index("ik")

t = meta.assign(k=meta["item"].astype(str).str.strip().str.lower())
resid = t["k"].value_counts()
resid = resid[resid > 1]
print(f"\nresidual duplicate item texts after filtering: {len(resid)}")
for k in resid.index[:10]:
    for _, x in t[t.k == k].iterrows():
        print(f"    {x['q'][:44]:44} | {ascii_(x['item'])[:60]}")

for cond in CONDITIONS:
    sub = rg[rg.condition == cond]
    m = sub.pivot_table(index="ik", columns="model", values="response")
    m = m[m.notna().sum(axis=1) >= MIN_MODELS]
    m = m[m.std(axis=1, ddof=1) > 0]
    m.to_pickle(os.path.join(CACHE, f"m_{cond}.pkl"))
    print(f"cached {cond}: {m.shape[0]} items x {m.shape[1]} models "
          f"(missing cells: {m.isna().mean().mean():.3%})")

meta.to_pickle(os.path.join(CACHE, "meta.pkl"))
print("cached meta:", meta.shape[0], "items")
