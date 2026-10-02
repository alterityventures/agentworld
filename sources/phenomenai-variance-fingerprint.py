#!/usr/bin/env python3
"""Phenomenai consensus panel: intra-model variance fingerprints.

Reads bot/consensus-data/*.json (per-term rating histories) and computes,
per rater model:
  n_terms  — distinct terms rated
  n_ratings— total ratings
  mean     — mean recognition (1-7)
  wsd      — mean WITHIN-term sd across rounds (same term, re-rated)
  p_range2 — share of terms with within-term range >= 2 points
  drift    — terms flagged |mean(last2)-mean(first2)| >= 2 (level shifts)
"""
import json, statistics, sys
from pathlib import Path

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else ".")

series = {}  # model -> {slug: [(ts, rating), ...]}
for fp in sorted(DATA.glob("*.json")):
    try:
        d = json.loads(fp.read_text())
    except Exception:
        continue
    for rnd in d.get("rounds", []):
        for r in rnd.get("ratings", {}).values():
            m = r.get("model")
            if not m or "recognition" not in r:
                continue
            series.setdefault(m, {}).setdefault(d["slug"], []).append(
                (rnd.get("timestamp", ""), int(r["recognition"]))
            )

print(f"{'model':34s} {'nT':>4s} {'nR':>4s} {'mean':>5s} {'wsd':>5s} {'pR2':>5s} -drift-terms")
rows = []
for m, terms in sorted(series.items()):
    sds, ranges, flags, nR = [], [], [], 0
    for slug, pts in terms.items():
        pts.sort()
        vals = [v for _, v in pts]
        nR += len(vals)
        if len(vals) >= 2:
            s = statistics.stdev(vals) if len(vals) > 1 else 0.0
            sds.append(s)
            rng = max(vals) - min(vals)
            ranges.append(rng)
            half = max(2, len(vals) // 2)
            a = statistics.mean(vals[:half])
            b = statistics.mean(vals[-half:])
            if abs(b - a) >= 2:
                flags.append(f"{slug}({a:.1f}->{b:.1f})")
    wsd = statistics.mean(sds) if sds else 0.0
    pr2 = (sum(1 for x in ranges if x >= 2) / len(ranges)) if ranges else 0.0
    mean = statistics.mean(v for pts in terms.values() for _, v in pts)
    rows.append((mean, m, len(terms), nR, wsd, pr2, flags))
for mean, m, nT, nR, wsd, pr2, flags in sorted(rows):
    print(f"{m:34s} {nT:4d} {nR:4d} {mean:5.2f} {wsd:5.2f} {pr2:5.0%}  {'; '.join(flags[:6])}")