#!/usr/bin/env python3
"""Step 4 -- Onboard a held-out model onto the frozen bus (Stage B).

Trains only the new model's adapter pair (bus + source adapters stay frozen),
using self-reconstruction + consensus alignment on a small calibration set.

    python scripts/04_onboard_model.py --init-ckpt runs/bus_lqsf/ckpt.pt \
        --new olmo2_7b --device cuda:0 --out runs/onboard_olmo

Writes <out>/ckpt.pt with the new model attached. The source models are read
from the frozen checkpoint; --new can be any key in configs/models.yaml.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uab.config import load_yaml
from uab.onboard import onboard_model


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/default.yaml")
    ap.add_argument("--init-ckpt", required=True, help="frozen bus checkpoint from Step 3")
    ap.add_argument("--new", default=None, help="model key to onboard (default: config new_key)")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--out", default="runs/onboard")
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    cfg = load_yaml(a.config)
    source_keys = cfg["train"]["source_keys"]
    new = a.new or cfg["onboard"]["new_key"]
    _, final = onboard_model(source_keys, new, a.init_ckpt, cfg["onboard"],
                             device=a.device, out_dir=a.out, root=a.root)
    print("final:", json.dumps(final))


if __name__ == "__main__":
    main()
