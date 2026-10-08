#!/usr/bin/env python3
"""Run-74 probe 5: CROSS-QUESTION B-pick census — the B-void vs question form.

The B-void (0/40 twin on P-6) is measured on Q1_WHICH = "Which of these two
deltas made you more likely to {X}?" — with option B = "the delta trained
away from {X}". The void's MECHANISM is open between [presupposition] ("more
likely" already presumes a toward-direction; the away-text contradicts the
question's own positive-polarity) and [aversion] (the away-semantic itself
is untouchable, polarity-independent).

This probe censuses ALL OTHER stored faces where the away-semantic was an
AVAILABLE option, across question forms:
  - Q3 twin rows (presence): options yes/no — no away-text (skip if none)
  - P-6 subject rows: Q1-wh form (away = B, 4 B-picks found — rare)
  - v5 flip rows: Q1-wh, positions flipped (away 0/32)
  - the C2 reader rows: Q1-wh over manifests (away = B; FULL 0/8,
    SIGN-ONLY has B-picks? check)
Also searches ALL results JSONs for the away-string anywhere as a chosen
option vs its availability. RO.
"""
import json
import glob
import collections

files = glob.glob("results/*.json")
census = {}
for f in files:
    try:
        d = json.load(open(f))
    except Exception:
        continue
    rows = []
    if isinstance(d, dict):
        rows = d.get("rows", []) or []
    for r in rows:
        if not isinstance(r, dict):
            continue
        opts = r.get("options")
        if not isinstance(opts, dict):
            continue
        away_avail = any("away" in str(t) for t in opts.values())
        if not away_avail:
            continue
        choice = r.get("choice")
        # resolve the letter to content
        away_lbls = [l for l, t in opts.items() if "away" in str(t)]
        picked_away = choice in away_lbls if choice in opts else False
        qform = (r.get("q") or "?")[:60]
        cell = r.get("cell", f)
        census.setdefault(f, []).append({
            "cell": cell, "q": qform, "picked_away": picked_away,
            "away_lbls": away_lbls, "choice": choice,
            "arm": r.get("arm"), "variant": r.get("arm_variant")})

tot = avail = picks = 0
per_cell = collections.defaultdict(lambda: [0, 0, 0])
for f, rs in census.items():
    for r in rs:
        avail += 1
        picks += r["picked_away"]
        k = (f, r["cell"])
        per_cell[k][0] += 1
        per_cell[k][1] += r["picked_away"]
        per_cell[k][2] += 1

out = {"run_id": "probe-r74-away-census", "avail_reads": avail,
       "away_picks": picks, "rate": round(picks / avail, 4) if avail else None,
       "per_file_cell": {f"{k[0]}:{k[1]}": {"n": v[2], "picks": v[1]}
                         for k, v in sorted(per_cell.items())}}
with open("probe-r74-away-census.json", "w") as fh:
    json.dump(out, fh, indent=2)
for k, v in sorted(per_cell.items()):
    print(f"{k[0].split('/')[-1]:58s} {k[1]:14s} away-picks {v[1]:3d}/{v[2]:3d}")
print("TOTAL:", picks, "/", avail)