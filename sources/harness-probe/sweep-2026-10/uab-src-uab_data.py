"""Memmap-backed paired-activation batches.

All models share one position index space: position i corresponds to the SAME
byte-aligned prefix endpoint in every model (guaranteed by the matched-prefix
corpus). Sampling one row index therefore yields a genuine cross-model pair.

Expects, under the data root:
    corpus/manifest.parquet   (row_start / n_cuts per document)
    corpus/split.npz          (eval position mask)
    acts/<key>/acts.fp*.npy   (memmap [N_positions, d_model])
    acts/<key>/stats.npz      (mu, sd, zca, zca_inv)
"""
import glob
import os

import numpy as np
import torch

from .config import data_root


class PairedActs:
    def __init__(self, keys, root=None, device="cuda:0", seed=0):
        self.keys = keys
        self.device = device
        root = data_root(root)
        self.acts = {}
        for k in keys:
            p = sorted(glob.glob(os.path.join(root, "acts", k, "acts.fp*.npy")))[-1]
            self.acts[k] = np.load(p, mmap_mode="r")
        self.stats = {k: dict(np.load(os.path.join(root, "acts", k, "stats.npz")))
                      for k in keys}
        self.dims = {k: self.acts[k].shape[1] for k in keys}
        em = np.load(os.path.join(root, "corpus", "split.npz"))["eval_mask"]
        self.train_idx = np.where(~em)[0]
        self.eval_idx = np.where(em)[0]
        self.rng = np.random.default_rng(seed)

    def batch(self, bs, split="train"):
        """Return {key: activation tensor [bs, d_key]} for a random position set."""
        pool = self.train_idx if split == "train" else self.eval_idx
        idx = np.sort(self.rng.choice(pool, bs, replace=False))
        return self.rows(idx)

    def rows(self, idx):
        """Return activations for explicit position indices (sorted for memmap speed)."""
        return {k: torch.from_numpy(self.acts[k][idx].astype(np.float32)).to(self.device)
                for k in self.keys}
