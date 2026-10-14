#!/usr/bin/env python3
"""Step 5 -- Evaluate a bus: cross-model retrieval (R@1/R@10) and self-FVE.

    python scripts/05_evaluate.py --ckpt runs/onboard_olmo/ckpt.pt \
        --keys llama3b qwen4b smollm falcon3_3b olmo2_7b --device cuda:0

Prints the directed retrieval matrix and per-model self-FVE, and writes them to
<ckpt-dir>/eval.json.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uab.config import load_yaml
from uab.eval import evaluate_bus


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/default.yaml")
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--keys", nargs="+", required=True, help="all models attached to this bus")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    cfg = load_yaml(a.config)["eval"]
    res = evaluate_bus(a.ckpt, a.keys, device=a.device, root=a.root,
                       n_positions=cfg["n_positions"], seed=cfg["seed"])

    print("\nself-FVE:")
    for k, v in res["self_fve"].items():
        print(f"  {k:14s} {v:.4f}")
    print("\nretrieval (R@1 / R@10):")
    for pair, m in res["retrieval"].items():
        print(f"  {pair:28s} {m['R@1']:6.2f} / {m['R@10']:6.2f}")

    out = os.path.join(os.path.dirname(a.ckpt), "eval.json")
    json.dump(res, open(out, "w"), indent=1)
    print(f"\nsaved -> {out}")


if __name__ == "__main__":
    main()
