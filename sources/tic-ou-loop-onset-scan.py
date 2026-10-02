#!/usr/bin/env python3
"""Onset sign for ASYMMETRIC stable loops: is 'no rise phase' universal?
Equal-coupling: onset = c - a < 0 (proven, verified). Asymmetric:
onset = c3*S12/S13 - a3 — sign not obvious. Scan stable asymmetric
loops (g < a1a2a3, g varied, c-vector varied) and record onset sign.
Also: does ANY stable 3-loop have onset > 0 (a rise phase like a chain)?
"""
import math
import numpy as np
import importlib.util
from pathlib import Path

def load(name, fname):
    spec = importlib.util.spec_from_file_location(
        name, str(Path(__file__).with_name(fname)))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

tl = load("tl", "tic-ou-loop.py")

print(f"{'rates':>16} {'g/g*':>6} {'c-vec':>18} {'onset':>9} {'rise?':>6}")
npos = 0
n = 0
import random
random.seed(3)
rows = []
# systematic: rate tuples x loop-gain fractions x coupling splits
for rates in [(1.0, 2.0, 4.0), (4.0, 2.0, 1.0), (1.0, 0.5, 2.0),
              (2.0, 2.0, 0.5), (0.5, 1.0, 4.0), (1.0, 4.0, 0.5),
              (3.0, 0.7, 1.3), (0.8, 2.5, 1.7)]:
    gstar = rates[0] * rates[1] * rates[2]
    for rel in [0.1, 0.5, 0.9]:
        g = rel * gstar
        # three coupling splits at fixed g
        for (c2, c3) in [(1.0, 1.0), (2.0, 0.5), (0.25, 2.0)]:
            c4 = g / (c2 * c3)
            A = tl.loop_A(rates[0], rates[1], rates[2], c2, c3, c4)
            if float(np.max(np.linalg.eigvals(A).real)) >= 0:
                continue
            S = tl.stationary_kron(A, np.eye(3))
            onset = float((S @ A.T)[0, 2] / S[0, 2])
            n += 1
            if onset > 0:
                npos += 1
            rows.append(dict(rates=list(rates), rel_g=rel, cvec=[c2, c3, c4],
                             onset=onset))
            print(f"{str(rates):>16} {rel:6.2f} ({c2:>4},{c3:>4},{c4:7.3f}) "
                  f"{onset:+9.4f} {'RISE' if onset > 0 else '':>6}")
print(f"\nstable asymmetric loops scanned: {n}; with rise phase (onset>0): {npos}")

# chain contrast at the same rate tuples (all should be +a1)
print("\nchain onsets at same rate tuples (must all equal +a1):")
for rates in [(1.0, 2.0, 4.0), (4.0, 2.0, 1.0), (0.5, 1.0, 4.0)]:
    A = tl.loop_A(rates[0], rates[1], rates[2], 1.0, 1.0, 0.0)
    S = tl.stationary_kron(A, np.eye(3))
    onset = float((S @ A.T)[0, 2] / S[0, 2])
    print(f"  {rates}: onset {onset:+.6f} (a1={rates[0]})")

Path(__file__).with_name("tic-ou-loop-onset-scan.json").write_text(
    __import__("json").dumps(dict(n=n, npos=npos, rows=rows), indent=1))
print("\nscan saved")