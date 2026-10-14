#!/usr/bin/env python3
"""Step 1 -- Build the matched-prefix corpus manifest.

Samples documents from OpenWebText / Alpaca / GSM8K / CodeContests and keeps only
prefix endpoints that are token boundaries in every source model simultaneously.

    python scripts/01_build_corpus.py --n-docs 120000

Writes <data>/corpus/manifest.parquet. Run once; shared by all models.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uab.config import load_yaml
from uab.corpus import build_manifest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/default.yaml")
    ap.add_argument("--keys", nargs="+", default=None,
                    help="model keys whose tokenizers must agree (default: source_keys)")
    ap.add_argument("--n-docs", type=int, default=120000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--root", default=None, help="data root (default: $UAB_DATA or ./data)")
    a = ap.parse_args()
    cfg = load_yaml(a.config)
    keys = a.keys or cfg["train"]["source_keys"]
    build_manifest(keys, n_docs=a.n_docs, seed=a.seed, root=a.root)


if __name__ == "__main__":
    main()
