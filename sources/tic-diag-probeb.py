#!/usr/bin/env python3
"""Diagnose which probe-B section failed (read results JSON)."""
import json
from pathlib import Path

d = json.load(open(Path(__file__).with_name("tic-ledger-loop-eps-results.json")))
print("status:", d["status"])
for k, v in d["sections"].items():
    if isinstance(v, dict) and "cells" in v:
        cells = v["cells"]
        wm = max(c["err_mine"] for c in cells)
        wc = max(c.get("curvature", 0.0) for c in cells)
        print(f"{k}: n={len(cells)} worst err_mine {wm:.2e} worst curvature {wc:.2e}")
    elif isinstance(v, list) and v and isinstance(v[0], dict):
        keys = [x for x in v[0] if any(t in x for t in ("err", "lyap", "diff", "ratio", "dJ", "dZ"))]
        worst = {}
        for x in keys:
            try:
                worst[x] = max(abs(float(c[x])) for c in v)
            except (KeyError, TypeError, ValueError):
                pass
        print(f"{k}: worst {worst}")
    else:
        print(f"{k}: (other)")