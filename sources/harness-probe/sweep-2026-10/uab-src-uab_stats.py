"""Per-model normalization statistics: mean, std, and regularized ZCA whitening.

For each model we estimate, from a subsample of the TRAIN split:
    mu, sd            per-dimension mean / std  (z-scoring)
    zca, zca_inv      regularized ZCA whitening matrix and its inverse

ZCA whitening removes the strong anisotropy some models exhibit (a few
directions dominating the variance), which otherwise lets the bus align models
on trivial magnitude cues instead of content.

Also computes the document-level train/eval split mask (no position leakage:
whole documents go to eval, never individual positions from a train document).

Outputs:
    <data>/corpus/split.npz          eval_mask [N_positions]
    <data>/acts/<key>/stats.npz      mu, sd, zca, zca_inv
"""
import glob
import os

import numpy as np
import pandas as pd

from .config import data_root

# ZCA regularization: floor eigenvalues at rho * mean(eigenvalue) before
# inverse-sqrt, so near-zero directions are not blown up.
ZCA_RHO = 1e-2
# Subsample stride for moment/covariance estimation (~200K rows is ample).
SUBSAMPLE_STRIDE = 7


def get_split(root=None, eval_frac=0.02, seed=0):
    """Return the eval-position boolean mask, computing it once if needed."""
    root = data_root(root)
    p = os.path.join(root, "corpus", "split.npz")
    if os.path.exists(p):
        return np.load(p)["eval_mask"]
    df = pd.read_parquet(os.path.join(root, "corpus", "manifest.parquet"))
    rng = np.random.default_rng(seed)
    eval_docs = rng.random(len(df)) < eval_frac        # document-level split
    n = int(df["n_cuts"].sum())
    mask = np.zeros(n, dtype=bool)
    for rs, nc in zip(df.loc[eval_docs, "row_start"], df.loc[eval_docs, "n_cuts"]):
        mask[int(rs): int(rs) + int(nc)] = True
    np.savez(p, eval_mask=mask)
    print(f"split: {mask.sum()} eval / {n - mask.sum()} train positions")
    return mask


def _zca(z):
    """Return (W, W_inv) for regularized ZCA whitening of row-vectors z."""
    cov = (z.T @ z) / len(z)
    lam, U = np.linalg.eigh(cov)
    lam = np.maximum(lam, 0) + ZCA_RHO * lam.mean()
    W = (U * (lam ** -0.5)) @ U.T
    W_inv = (U * (lam ** 0.5)) @ U.T
    return W, W_inv


def compute_stats(key, root=None):
    """Estimate and save normalization stats for one model."""
    root = data_root(root)
    eval_mask = get_split(root)
    acts_path = sorted(glob.glob(os.path.join(root, "acts", key, "acts.fp*.npy")))[-1]
    a = np.load(acts_path, mmap_mode="r")
    train_idx = np.where(~eval_mask)[0]
    sub = train_idx[::SUBSAMPLE_STRIDE]
    s = a[sub].astype(np.float64)
    mu = s.mean(0)
    sd = s.std(0) + 1e-6
    z = (s - mu) / sd
    zca, zca_inv = _zca(z)
    out = os.path.join(root, "acts", key, "stats.npz")
    np.savez(out,
             mu=mu.astype(np.float32), sd=sd.astype(np.float32),
             zca=zca.astype(np.float32), zca_inv=zca_inv.astype(np.float32))
    print(f"{key}: stats saved -> {out}")
