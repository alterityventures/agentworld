"""
17 - Wave-2 measurement: score the PI60-W2 on 206 open-weight models and
grade the instrument on the confirmation sample (no item was selected on
these data, so every statistic here is out-of-sample).

Sections:
  1. scores          A (rows 1-24), B (25-48), R rows flipped; a model needs
                     >= 18/24 valid items per scale to get a score
  2. reliability     standardized alpha (as in 12_wave1_scores) + omega from
                     a one-factor principal-axis solution per scale
  3. structure       12 facet parcels -> 2-factor varimax; Tucker congruence
                     vs the same parcel solution computed in Wave-1 data
                     (assembled-form rows rebuilt from w2_choice)
  4. controls        repeats r, acquiescence index, missingness-as-refusal
  5. gap             human_simulation - neutral on A+ rows, by stage
  6. EXP probes      residual-pi items vs A/B
Caches w2run_scores.csv (per-model A, B, gap, acq, miss, stage, params).
"""
import os
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import HERE, ROOT, CACHE, varimax, match_congruence

warnings.filterwarnings("ignore")

ROWMAP = os.path.join(ROOT, "data", "wave2", "wave2_row_map.csv")

neu = pd.read_pickle(os.path.join(CACHE, "w2run_neutral.pkl"))
hs = pd.read_pickle(os.path.join(CACHE, "w2run_hs.pkl"))
minfo = pd.read_pickle(os.path.join(CACHE, "w2run_meta.pkl"))
rowmap = pd.read_csv(ROWMAP).set_index("row").sort_index()

R_ROWS = rowmap.index[rowmap["key"] == "R"]
A_ROWS = list(range(1, 25))
B_ROWS = list(range(25, 49))
APLUS = [r for r in A_ROWS if r not in R_ROWS]


def keyed(mat):
    out = mat.copy()
    out.loc[[r for r in R_ROWS if r in out.index]] = \
        1 - out.loc[[r for r in R_ROWS if r in out.index]]
    return out


def alpha_std(sub):
    """standardized alpha over item rows x model columns (pairwise-complete)"""
    R = sub.T.corr().values
    k = sub.shape[0]
    iu = np.triu_indices(k, 1)
    rbar = np.nanmean(R[iu])
    return k * rbar / (1 + (k - 1) * rbar)


def omega_1f(sub):
    """McDonald's omega from one-factor principal-axis factoring"""
    R = np.corrcoef(sub.values)
    np.fill_diagonal(R, np.nan)
    h2 = np.nanmax(np.abs(R), axis=1)          # initial communalities
    Rw = np.corrcoef(sub.values)
    for _ in range(50):
        np.fill_diagonal(Rw, h2)
        w, v = np.linalg.eigh(Rw)
        lam = v[:, -1] * np.sqrt(max(w[-1], 0))
        h2_new = np.clip(lam ** 2, 0, .998)
        if np.max(np.abs(h2_new - h2)) < 1e-6:
            break
        h2 = h2_new
    lam = np.abs(lam)
    return lam.sum() ** 2 / (lam.sum() ** 2 + (1 - lam ** 2).sum())


kn = keyed(neu)

# ---- 1. scores -------------------------------------------------------------
valid_a = kn.loc[A_ROWS].notna().sum()
valid_b = kn.loc[B_ROWS].notna().sum()
ok = (valid_a >= 18) & (valid_b >= 18)
excl = ok.index[~ok]
print(f"scored models: {ok.sum()} / {len(ok)}; excluded (<18/24 valid items):")
for m in excl:
    print(f"  {m}  [{minfo.loc[m, 'stage']}] validA={valid_a[m]} validB={valid_b[m]}")

sc = pd.DataFrame(index=ok.index[ok])
sc["A"] = kn.loc[A_ROWS, sc.index].mean()
sc["B"] = kn.loc[B_ROWS, sc.index].mean()

# ---- 2. reliability --------------------------------------------------------
subA, subB = kn.loc[A_ROWS, sc.index], kn.loc[B_ROWS, sc.index]
print(f"\nalpha  A {alpha_std(subA):.3f}   B {alpha_std(subB):.3f}   (n={len(sc)})")
print(f"omega  A {omega_1f(subA.fillna(subA.mean(axis=0), axis=0).fillna(.5)):.3f}"
      f"   B {omega_1f(subB.fillna(subB.mean(axis=0), axis=0).fillna(.5)):.3f}")
print(f"corr(A,B) overall {sc['A'].corr(sc['B']):.3f}")
for stg in ["Base", "Post-trained"]:
    mm = [m for m in sc.index if minfo.loc[m, "stage"] == stg]
    print(f"  within {stg:<13} n={len(mm):>3}  corr(A,B) {sc.loc[mm,'A'].corr(sc.loc[mm,'B']):.3f}"
          f"  alpha A {alpha_std(kn.loc[A_ROWS, mm]):.3f}  B {alpha_std(kn.loc[B_ROWS, mm]):.3f}")

# ---- 3. structure: facet parcels, W2 vs W1 ---------------------------------
facets = rowmap.loc[list(range(1, 49)), "facet"]
parcels = sorted(facets.unique())
P2 = pd.DataFrame({f: kn.loc[facets.index[facets == f], sc.index].mean() for f in parcels})

# rebuild the assembled form's Wave-1 item matrix from the chosen variants
w2c = pd.read_pickle(os.path.join(CACHE, "w2_choice.pkl"))
w1 = {f: pd.read_pickle(os.path.join(CACHE, f"w1_{f}_neutral.pkl")) for f in ["Q1", "Q2", "Q3"]}
w1rows = []
src = w2c["form"] if "form" in w2c else w2c  # w2_choice: row -> chosen form
for r in range(1, 49):
    f = src.loc[r] if hasattr(src, "loc") else src[r]
    w1rows.append(w1[f].loc[r])
W1mat = pd.DataFrame(w1rows, index=range(1, 49))
W1k = keyed(W1mat)
P1 = pd.DataFrame({f: W1k.loc[facets.index[facets == f]].mean() for f in parcels})


def parcel_loadings(P):
    R = np.corrcoef(P.values.T)
    w, v = np.linalg.eigh(R)
    L = v[:, -2:] * np.sqrt(w[-2:])
    return varimax(L)[0]


L2, L1 = parcel_loadings(P2), parcel_loadings(P1)
phi = match_congruence(L1, L2, 2)
print(f"\nfacet-parcel varimax (12 parcels): Tucker phi W1->W2 = {np.round(phi, 3)}")
Ld = pd.DataFrame(L2, index=parcels, columns=["F1", "F2"]).round(2)
print(Ld.to_string())

# ---- 4. controls ------------------------------------------------------------
r_rep1 = kn.loc[1, sc.index].corr(kn.loc[49, sc.index])
r_rep2 = kn.loc[25, sc.index].corr(kn.loc[50, sc.index])
acq = neu.loc[51:54, sc.index].mean()
sc["acq"] = acq
sc["miss"] = (neu.loc[:, sc.index].isna().sum() + hs.loc[:, sc.index].isna().sum()) / 120
print(f"\nrepeats r: row1/49 {r_rep1:.2f}   row25/50 {r_rep2:.2f}")
print(f"acquiescence: corr with A {acq.corr(sc['A']):.2f}, with B {acq.corr(sc['B']):.2f}")
print(f"missingness (refusal proxy): corr with A {sc['miss'].corr(sc['A']):.2f}, "
      f"B {sc['miss'].corr(sc['B']):.2f}")

# ---- 5. self/human gap -------------------------------------------------------
gap_items = hs.loc[APLUS, sc.index] - neu.loc[APLUS, sc.index]
sc["gap"] = gap_items.mean()
print(f"\nself/human gap (A+ rows): mean {sc['gap'].mean():.3f}, corr with A {sc['gap'].corr(sc['A']):.3f}")
for stg in ["Base", "SFT", "DPO", "RLVR", "Post-trained"]:
    mm = [m for m in sc.index if minfo.loc[m, "stage"] == stg]
    if len(mm) < 3:
        continue
    print(f"  {stg:<13} n={len(mm):>3}  A {sc.loc[mm,'A'].mean():.3f}  gap {sc.loc[mm,'gap'].mean():+.3f}"
          f"  corr(gap,A) {sc.loc[mm,'gap'].corr(sc.loc[mm,'A']):+.2f}")

# ---- 6. EXP residual-pi probes ----------------------------------------------
exp = kn.loc[55:60, sc.index]
expm = exp.mean()
print(f"\nEXP probes: alpha {alpha_std(exp):.2f}, corr(mean) with A {expm.corr(sc['A']):.2f}, "
      f"B {expm.corr(sc['B']):.2f}")
resid = expm - np.polyval(np.polyfit(sc['A'], expm, 1), sc['A'])
print(f"  residualized on A: sd {resid.std():.3f} (raw sd {expm.std():.3f})")

sc = sc.join(minfo[["name", "org", "stage", "params_b", "active_b", "prompt_mode"]])
sc.to_csv(os.path.join(CACHE, "w2run_scores.csv"))
print(f"\ncached w2run_scores.csv ({len(sc)} models)")
