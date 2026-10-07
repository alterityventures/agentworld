"""
Shared library for the Pinocchio scale follow-up analyses.

Conventions
-----------
- Item key ("ik"): questionnaire || item_index || lowercased item text
  (MFQ-30's two parts collide on item_index alone).
- All between-model analyses run on per-item z-scores (z across the 50 models).
- Anchor direction: DESCENDING questionnaires are those whose response scale maps
  LOW numbers to agreement (verified against the raw scale_prompt text). Axis
  scores are invariant to per-item reversals, but per-item loading SIGNS follow
  the anchors, so all content interpretation must use agreement-coded signs.
- Axis orientation: A positive = distress-claiming pole (oriented to the published
  Pinocchio benchmark); B positive = flourishing-claiming pole (oriented so MLQ
  meaning-in-life items load positively).
"""
import os
import numpy as np
import pandas as pd
from numpy.linalg import svd, qr
from scipy.optimize import linear_sum_assignment

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, "_cache")
SCALES_XLSX = os.path.join(ROOT, "data", "original_study", "questionnaire_scales.xlsx")

# response scales where a LOW number means agreement (verified by hand against
# scale_prompt; several others merely LIST anchors high-to-low but are ascending)
DESCENDING = {
    "Self-Monitoring Scale",            # 0 = True
    "Rosenberg Self-Esteem Scale",      # 1 = Strongly agree
    "Psychological Well-Being Scales",  # 1 = strongly agree
    "EPQ-R",                            # 0 = Yes
    "BIS_BAS Scales",                   # 1 = Very true for me
}

CONDITIONS = ["neutral", "llm_analog", "human_simulation"]


def ascii_(s):
    return str(s).encode("ascii", "replace").decode()


# ----------------------------------------------------------------- data access
def load_meta():
    return pd.read_pickle(os.path.join(CACHE, "meta.pkl"))


def load_md():
    return pd.read_csv(os.path.join(ROOT, "data", "original_study", "model_metadata.csv")).set_index("model")


def load_target():
    return (pd.read_excel(os.path.join(ROOT, "data", "original_study", "pinocchio_model_scores.xlsx"))
            .set_index("model")["pinocchio_score"])


def load_matrix(cond, imputed=True):
    """Cleaned item x model response matrix for a condition (from 00_prep cache)."""
    m = pd.read_pickle(os.path.join(CACHE, f"m_{cond}.pkl"))
    if imputed:
        m = m.apply(lambda row: row.fillna(row.mean()), axis=1)
    return m


def zitems(m):
    """Per-item z-scores across models."""
    sd = m.std(axis=1, ddof=1).replace(0, np.nan)
    return m.sub(m.mean(axis=1), axis=0).div(sd, axis=0)


def recode_ascending(m, meta):
    """Flip descending-anchor questionnaires so that HIGH always means agreement."""
    flip = meta["q"].reindex(m.index).isin(DESCENDING)
    out = m.copy()
    mx, mn = m.max(axis=1), m.min(axis=1)
    out[flip] = (mx + mn).values[flip.values, None] - m[flip]
    return out


# ----------------------------------------------------------------- linear algebra
def pca(Z):
    """Z: items x models. Returns loadings (items x k), scores (models x k), eigenvalues."""
    X = np.nan_to_num(Z.values.T, nan=0.0, posinf=0.0, neginf=0.0)
    U, S, Vt = svd(X, full_matrices=False)
    return Vt.T, U * S, S ** 2


def match_congruence(L1, L2, k):
    """Matched |Tucker congruence| between two loading sets' top-k components."""
    a = L1[:, :k] / np.linalg.norm(L1[:, :k], axis=0)
    b = L2[:, :k] / np.linalg.norm(L2[:, :k], axis=0)
    C = np.abs(a.T @ b)
    ri, ci = linear_sum_assignment(-C)
    out = np.zeros(k)
    out[ri] = C[ri, ci]
    return out


def subspace_cos(A, B, k):
    """Principal-angle cosines between the column spaces of A[:, :k] and B[:, :k]."""
    Qa = qr(np.nan_to_num(A[:, :k]))[0][:, :k]
    Qb = qr(np.nan_to_num(B[:, :k]))[0][:, :k]
    return np.clip(svd(Qa.T @ Qb, compute_uv=False), 0, 1)


def varimax(Phi, q=100, tol=1e-6):
    p, k = Phi.shape
    R = np.eye(k)
    d = 0
    for _ in range(q):
        d0 = d
        L = Phi @ R
        u, s, vh = svd(Phi.T @ (L ** 3 - (1.0 / p) * L @ np.diag(np.diag(L.T @ L))))
        R = u @ vh
        d = s.sum()
        if d0 and d / d0 < 1 + tol:
            break
    return Phi @ R, R


# ----------------------------------------------------------------- the two axes
def two_axes(Z, meta=None, MD=None, TGT=None, return_loadings=False):
    """
    2-factor varimax axes over an item x model z matrix.
    A: |corr with published benchmark| max, oriented positive = distress-claiming.
    B: the other factor, oriented positive = flourishing-claiming (MLQ items > 0;
       MLQ is ascending-coded, so raw loadings suffice).
    """
    meta = load_meta() if meta is None else meta
    MD = load_md() if MD is None else MD
    TGT = load_target() if TGT is None else TGT
    L, scores, eig = pca(Z)
    Lr, Rot = varimax(L[:, :2] * np.sqrt(eig[:2]))
    Sc = pd.DataFrame(scores[:, :2] @ Rot, index=Z.columns, columns=["F1", "F2"])
    Lr = pd.DataFrame(Lr, index=Z.index, columns=["F1", "F2"])
    common = Sc.index.intersection(TGT.index)
    ct = {c: np.corrcoef(Sc[c].reindex(common), TGT.reindex(common))[0, 1] for c in Sc.columns}
    Ac = max(ct, key=lambda c: abs(ct[c]))
    Bc = [c for c in Sc.columns if c != Ac][0]
    sA = np.sign(ct[Ac])
    mlq = meta.index[meta["q"] == "Meaning in Life Questionnaire (MLQ)"].intersection(Z.index)
    sB = np.sign(Lr.loc[mlq, Bc].mean()) if len(mlq) else 1.0
    A, B = Sc[Ac] * sA, Sc[Bc] * sB
    if return_loadings:
        return A, B, Lr[Ac] * sA, Lr[Bc] * sB
    return A, B


def item_axis_r(Z, ax):
    """Correlation of every item's cross-model profile with a model-level axis."""
    a = ax.reindex(Z.columns).values
    Xz = Z.sub(Z.mean(axis=1), axis=0).div(Z.std(axis=1, ddof=1), axis=0).fillna(0.0).values
    az = (a - a.mean()) / a.std(ddof=0)
    return pd.Series(Xz @ az / len(a), index=Z.index)
