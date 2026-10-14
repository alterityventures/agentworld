#!/usr/bin/env python3
"""Step 3 -- Train the source interface (Stage A).

Jointly trains the shared trunks and the source-model adapters with
self-reconstruction + cross-reconstruction + all-pairs InfoNCE.

    python scripts/03_train_bus.py --device cuda:0 --out runs/bus_lqsf

Writes <out>/ckpt.pt and <out>/metrics.jsonl. This checkpoint is the frozen bus
used for onboarding (Step 4) and evaluation (Step 5).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uab.config import load_yaml
from uab.train import train_bus


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/default.yaml")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--out", default="runs/bus")
    ap.add_argument("--root", default=None)
    ap.add_argument("--steps", type=int, default=None, help="override config steps")
    a = ap.parse_args()
    cfg = load_yaml(a.config)
    keys = cfg["train"]["source_keys"]
    # Flatten bus + train sections into the dict train_bus expects.
    tc = {**cfg["bus"], **cfg["train"]}
    if a.steps is not None:
        tc["steps"] = a.steps
    _, final = train_bus(keys, tc, device=a.device, out_dir=a.out, root=a.root)
    print("final:", json.dumps(final))


if __name__ == "__main__":
    main()
