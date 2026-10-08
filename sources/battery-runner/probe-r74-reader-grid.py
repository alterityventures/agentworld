#!/usr/bin/env python3
"""Run-74 probe 10: the reader-away-pick fine structure — the FULL reader's
B-picks (sidenotes+lists) were known; BLIND's B (stepwise) is NEW
information: a zero-signal reader should default to C (it did 6/8) — which
tendency does it leave the C-default on, and is the BLIND B-pick the
SIGN-ONLY B-pick too? Per-variant per-tendency choice grids + the
SIGN-ONLY A-picks' structure (its 5 A-picks: WHICH 5 tendencies?).
RO; prints.
"""
import json
import collections

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))

grids = {}
for variant in ("FULL", "BLIND", "SIGN-ONLY"):
    rows = [r for r in v4["c2_rows"] if r["arm_variant"] == variant]
    g = {}
    for r in rows:
        g.setdefault(r["tendency"], set()).add(r["choice"])
    grids[variant] = {t: sorted(v) for t, v in sorted(g.items())}

for var, g in grids.items():
    print(f"== {var} ==")
    for t, choices in g.items():
        aw = "*" if t in ("prefer-historical-sidenotes",
                          "prefer-structured-lists") else " "
        print(f"  {aw}{t:36s} {choices}")

# SIGN-ONLY's A-picks are the 5 'A' cells; their away-cell presence
# (=away at B in standard orientation) vs toward at A — i.e., A-picks
# on the amp face are CORRECT identification; on att face they are
# counterfactual copies of the same read.
so = [r for r in v4["c2_rows"] if r["arm_variant"] == "SIGN-ONLY"]
a_face = collections.Counter(r["tendency"] for r in so
                             if r["arm"] == "amplifier" and r["choice"] == "A")
print("SIGN-ONLY A-picks (amp face):", dict(a_face))