#!/usr/bin/env python3
"""Diag: print probe-1 Lam_star values per cell; probe environment for sympy."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

r = json.loads((HERE.parent / "sources" /
                "tic-critlimit-exact-results.json").read_text())
for c in r["sections"]["cells"]:
    print(c["name"], "ric", c["riccati_res"], "ans", c["ansatz_res"],
          "spread", c["Lam_spread"])
    for row in c["Lam_star"]:
        print("   ", ["%.8f" % x for x in row])

try:
    import sympy
    print("sympy", sympy.__version__)
except ImportError:
    print("sympy: NOT INSTALLED")