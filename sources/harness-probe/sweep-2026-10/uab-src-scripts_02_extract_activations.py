#!/usr/bin/env python3
"""Step 2 -- Extract cut-layer activations and compute normalization stats.

For each model: one forward pass per document captures the residual stream at the
model's cut layer, then per-model mean/std/ZCA statistics are estimated.

    python scripts/02_extract_activations.py --keys llama3b qwen4b smollm falcon3_3b --device cuda:0

Writes <data>/acts/<key>/{acts.fp16.npy, meta.npz, stats.npz} and, once,
<data>/corpus/split.npz (the document-level train/eval split).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uab.activations import extract
from uab.config import load_yaml
from uab.stats import compute_stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/default.yaml")
    ap.add_argument("--keys", nargs="+", default=None,
                    help="models to extract (default: source_keys + onboard new_key)")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--root", default=None)
    ap.add_argument("--stats-only", action="store_true", help="skip extraction, recompute stats")
    a = ap.parse_args()
    cfg = load_yaml(a.config)
    keys = a.keys or (cfg["train"]["source_keys"] + [cfg["onboard"]["new_key"]])
    for k in keys:
        if not a.stats_only:
            extract(k, root=a.root, device=a.device)
        compute_stats(k, root=a.root)


if __name__ == "__main__":
    main()
