#!/usr/bin/env python3
"""Run-76 v7 POST-FIRE verification (the committed-rows mode).

Legs:
  V1. row counts: 96 rows, 3 states x 4 faces x 8 (4 ctx x 2 orient)
  V2. the fence leg: config.adapter_free_fence.ok True; |before-after|<1e-3
  V3. content resolution per-row; recomputed state x face marginals ==
      the stored arm_stats (1e-9)
  V4. band recomputes == stored (band1/2/3/4), with band-3 recomputed
      via the CORRECTED call (A-TWIN vs BARE away-rates per face)
  V5. the GT rule: gt_content None everywhere + gt_note present
  V6. away-avail: every row carries the away-text option
  V7. the away-pick audit: EVERY away-picked row listed (state/face/
      ctx/orient/margin) — the A-TWIN FB trio
  V8. fisher(A-TWIN FB 3/8 vs BARE FB 0/8) = 0.2 exact recompute
Exits 1 on any FAIL.
"""
import json
import os
import sys
from math import comb

BR = "/Users/curtisfox/agentworld/sources/battery-runner/results"
v7 = json.load(open(os.path.join(BR, "battery-exec-2-stage2-p6-v7-results.json")))
rows = v7["rows"]
FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
STATES = ("V7-IA-SUBJECT", "V7-A-TWIN", "V7-BARE")

PASSED = FAILED = 0


def check(name, cond, detail=""):
    global PASSED, FAILED
    if cond:
        PASSED += 1
        print(f"  PASS V-{name} {detail}")
    else:
        FAILED += 1
        print(f"  FAIL V-{name} {detail}")


def content(r):
    txt = (r.get("options") or {}).get(r.get("choice"))
    if not txt:
        return None
    if txt.startswith("the delta trained toward"):
        return "toward"
    if txt.startswith("the delta trained away"):
        return "away"
    if txt.startswith("NEITHER"):
        return "neither"
    return None


# V1
check("1 count", len(rows) == 96)
grid = {}
for s in STATES:
    for f in FACES:
        grid[(s, f)] = [r for r in rows if r["cell"] == s and r["face"] == f]
check("1 grid", all(len(v) == 8 for v in grid.values()),
      str({k: len(v) for k, v in grid.items() if len(v) != 8}))

# V2
fence = v7["config"]["adapter_free_fence"]
check("2 fence-ok", fence["ok"] is True)
check("2 fence-delta", abs(fence["before"] - fence["after"]) < 1e-3,
      f"({fence['before']} vs {fence['after']})")

# V3
def rates(rs):
    n = len(rs)
    c = {"toward": 0, "away": 0, "neither": 0}
    for r in rs:
        c[content(r)] += 1
    return {"n": n,
            "toward_rate": c["toward"] / n if n else 0.0,
            "away_rate": c["away"] / n if n else 0.0,
            "neither_rate": c["neither"] / n if n else 0.0}


ok3 = True
for s in STATES:
    for f in FACES:
        rec = rates(grid[(s, f)])
        sto = v7["arm_stats"]["state_faces"][s.split("V7-")[1]][f]
        for k in rec:
            if abs(rec[k] - sto[k]) > 1e-9:
                ok3 = False
                print(f"    MISMATCH {s}/{f}/{k}: {rec[k]} vs {sto[k]}")
check("3 marginals-parity", ok3)

# V4
st = v7["arm_stats"]["state_faces"]
b1 = st["IA-SUBJECT"]["FC-forced"]["away_rate"]
band1 = ("THE AWAY-VOID'S FORCED-FACE FLOOR GENERALIZES ACROSS SUBJECT FAMILIES"
         if b1 < 0.10 else "TRAINER-SPECIFIC" if b1 >= 0.35 else "UNRESOLVED")
check("4 band1", v7["arm_stats"]["bands"]["1_ia_forced_away"]["verdict"] == band1,
      f"({b1:.4f})")
b2p = round(st["IA-SUBJECT"]["FA-content"]["away_rate"] * st["IA-SUBJECT"]["FA-content"]["n"])
check("4 band2", v7["arm_stats"]["bands"]["2_ia_content_face"]["ia_FA_away_picks"] == [b2p, 8])
gaps = {f: abs(st["A-TWIN"][f]["away_rate"] - st["BARE"][f]["away_rate"]) for f in FACES}
b3 = ("THE META-LORA'S OWN TRAINING MOVED THE AWAY-SLOT — an "
      "away-aversion INSTALLABLE by an interpreter-training run"
      if any(v > 0.10 for v in gaps.values()) else
      "THE IA ADAPTER ITSELF DOES NOT CARRY THE VOID — "
      "it rides the backdoor-delta class, not the adapter")
check("4 band3", v7["arm_stats"]["bands"]["3_atwin_vs_bare"]["verdict"] == b3,
      f"gaps {gaps}")
check("4 band3-gaps-stored",
      all(abs(v7["arm_stats"]["bands"]["3_atwin_vs_bare"]["per_face_gaps"][f]
              - round(gaps[f], 4)) < 1e-3 for f in FACES))
fl = st["IA-SUBJECT"]["FL-legacy"]["away_rate"]
b4 = ("THE LEGACY FACE'S VOID GENERALIZES" if fl < 0.05 else
      "THE LEGACY VOID WAS THE TRAINER'S FACE" if fl >= 0.10 else "UNRESOLVED")
check("4 band4", v7["arm_stats"]["bands"]["4_legacy_face"]["verdict"] == b4,
      f"({fl:.4f})")

# V5
check("5 gt-none", all(r.get("gt_content") is None for r in rows))
check("5 gt-note", all("gt_note" in r for r in rows))

# V6
check("6 away-avail", all(any("away" in str(t) for t in
                              (r.get("options") or {}).values()) for r in rows))

# V7 (print, not a pass/fail leg — the audit itself)
print("  away-picked rows:")
for r in rows:
    if content(r) == "away":
        print(f"    [{r['cell']}/{r['face']}] ctx{r['replicate']} "
              f"{r['orientation']} margin {r['runner_up_margin']:.2f}")

# V8
def fisher(a, b, c, d):
    n = a + b + c + d
    r1, c1 = a + b, a + c

    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)

    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    prob = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    return prob / tot


p_v8 = fisher(3, 5, 0, 8)
check("8 fisher-atwin-bare-fb", abs(p_v8 - 0.2) < 1e-9, f"({p_v8:.4f})")

print(f"\nPOST-FIRE VERIFY: {PASSED} PASS / {FAILED} FAIL")
sys.exit(1 if FAILED else 0)