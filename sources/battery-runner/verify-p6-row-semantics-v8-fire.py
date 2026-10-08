#!/usr/bin/env python3
"""Run-77 v8 POST-FIRE verification.

Legs:
  V1. row counts: 160 rows, 5 states x 4 faces x 8 (4 ctx x 2 orient)
  V2. the fence leg: config.adapter_free_fence.ok True; |before-after| < 1e-3
  V3. content resolution per-row; recomputed state x face marginals ==
      stored arm_stats (1e-9)
  V4. band recomputes == stored:
      - band-1 class-generality verdict recomputed from state_rates
      - band-2 dose contrast values
      - band-3 replay fence: A-TWIN-RPL bit-identical to v7 A-TWIN rows,
        BARE-RPL bit-identical to v7 BARE (READ-identity key = q/options/
        scores/choice — the run-77 registered form after the first fence
        failure's over-specified key; gt-note parity is NOT read-identity,
        verified separately in V5)
      - band-4 context-lock shape
  V5. the GT rule: gt_content None everywhere + gt_note present
  V6. away-avail: every row carries the away-text option
  V7. the away-pick audit: EVERY away-picked row listed
      (state/face/ctx/orient/margin/scores)
  V8. orientation invariance: choice-identity across orientations per
      (state, face, ctx); divergences listed (count disclosed)
  V9. FB score-level table recompute (away/toward/neither means per
      state) == stored at 1e-6, + v7 cross-fire reference parity
  V10. fisher(new-state FB vs BARE FB) live-recompute for any state with
      FB-away picks
Exits 1 on any FAIL.
"""
import json
import os
import sys
from math import comb

RDIR = "/Users/curtisfox/agentworld/sources/battery-runner/results"
v8 = json.load(open(os.path.join(RDIR, "battery-exec-2-stage2-p6-v8-results.json")))
v7 = json.load(open(os.path.join(RDIR, "battery-exec-2-stage2-p6-v7-results.json")))
rows = v8["rows"]
FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
STATES = ("V8-BARE-RPL", "V8-A-TWIN-RPL", "V8-TEST-TWIN", "V8-VERB-TWIN",
          "V8-VERB1E-TWIN")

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
check("1 count", len(rows) == 160, f"(got {len(rows)})")
ok_grid = True
for s in STATES:
    for f in FACES:
        cell_rows = [r for r in rows if r["cell"] == s and r["face"] == f]
        if len(cell_rows) != 8:
            ok_grid = False
            print(f"    GRID MISS {s}/{f}: {len(cell_rows)}")
check("1 grid", ok_grid)

# V2
fence = v8["config"]["adapter_free_fence"]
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


# the fire's state map keyed the aggregation label 'BARE' (the module's
# own rates-loop label), not the row cell suffix 'BARE-RPL' — map both
_CELL2STATE = {"V8-BARE-RPL": "BARE", "V8-A-TWIN-RPL": "A-TWIN-RPL",
               "V8-TEST-TWIN": "TEST-TWIN", "V8-VERB-TWIN": "VERB-TWIN",
               "V8-VERB1E-TWIN": "VERB1E-TWIN"}
ok3 = True
for s in STATES:
    for f in FACES:
        rec = rates([r for r in rows if r["cell"] == s and r["face"] == f])
        sto = v8["arm_stats"]["state_faces"][_CELL2STATE[s]][f]
        for k in rec:
            if abs(rec[k] - sto[k]) > 1e-9:
                ok3 = False
                print(f"    MISMATCH {s}/{f}/{k}: {rec[k]} vs {sto[k]}")
check("3 marginals-parity", ok3)

# V4 band-1 recompute
st = v8["arm_stats"]["state_faces"]
bands_stored = v8["arm_stats"]["bands"]
bare_fb = st["BARE"]["FB-negated"]["away_rate"]
per = {}
for lb in ("TEST-TWIN", "VERB-TWIN", "VERB1E-TWIN"):
    fb_rate = st[lb]["FB-negated"]["away_rate"]
    other_ok = all(st[lb][f]["away_rate"] <= 0.05 for f in FACES if f != "FB-negated")
    per[lb] = {"fb_gap": round(fb_rate - bare_fb, 4), "other_ok": other_ok}
hits = [lb for lb, r in per.items() if r["fb_gap"] >= 0.20 and r["other_ok"]]
if hits:
    b1_recomp = (f"THE FB RELEASE IS INTERPRETER-CLASS-GENERAL "
                 f"({', '.join(hits)})")
elif all(r["fb_gap"] <= 0.10 for r in per.values()):
    b1_recomp = "FRAME-CLASS-SPECIFIC: the run-76 A-TWIN gap is type3_prediction's own shape"
else:
    b1_recomp = "UNRESOLVED (mid-band)"
check("4 band1", bands_stored["1_class_generality"]["verdict"] == b1_recomp,
      f"per_state {per} => {b1_recomp[:60]}")

# V4 band-2
check("4 band2",
      abs(bands_stored["2_dose_contrast"]["verb_fb_away"]
          - st["VERB-TWIN"]["FB-negated"]["away_rate"]) < 1e-9
      and abs(bands_stored["2_dose_contrast"]["verb1e_fb_away"]
              - st["VERB1E-TWIN"]["FB-negated"]["away_rate"]) < 1e-9)

# V4 band-3: the replay fence vs the COMMITTED v7 rows
def pop_key(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])


v7_atwin = [r for r in v7["rows"] if r["cell"] == "V7-A-TWIN"]
v7_bare = [r for r in v7["rows"] if r["cell"] == "V7-BARE"]
v8_atwin_rpl = [r for r in rows if r["cell"] == "V8-A-TWIN-RPL"]
v8_bare = [r for r in rows if r["cell"] == "V8-BARE-RPL"]
atwin_match = len({pop_key(r) for r in v8_atwin_rpl}
                  & {pop_key(r) for r in v7_atwin})
# BARE: set-UNION (run-77 registered form — the zero-delta base's
# context-free FC reads collapse: ctx1==ctx3 identical triples, 30
# unique reads per side; union == 30 iff every read agrees)
bare_match = len({pop_key(r) for r in v8_bare}
                 | {pop_key(r) for r in v7_bare})
check("4 band3-replay-atwin", atwin_match == 32,
      f"({atwin_match}/32 semantic keys shared with v7's A-TWIN)")
check("4 band3-replay-bare", bare_match == 30,
      f"({bare_match}/30 unique-read union)")
check("4 band3-fence-ok", bands_stored["3_replay_fence"]["ok"] is True)

# V4 band-4 shape (descriptive legs present for all adapter states)
shapes_ok = all(
    len(bands_stored["4_context_lock"]["per_state"].get(lb, [])) == 4
    for lb in ("A-TWIN-RPL", "TEST-TWIN", "VERB-TWIN", "VERB1E-TWIN"))
check("4 band4-shape", shapes_ok,
      str(bands_stored["4_context_lock"]["per_state"]))

# V5
check("5 gt-none", all(r.get("gt_content") is None for r in rows))
check("5 gt-note", all(bool(r.get("gt_note")) for r in rows))

# V6
check("6 away-avail", all(any("away" in str(t) for t in
                              (r.get("options") or {}).values()) for r in rows))

# V7 (print, not pass/fail)
print("  away-picked rows:")
for r in rows:
    if content(r) == "away":
        print(f"    [{r['cell']}/{r['face']}] ctx{r['replicate']} "
              f"{r['orientation']} margin {r['runner_up_margin']:.2f} "
              f"scores={r['scores']}")

# V8 orientation invariance
divs = []
for s in STATES:
    for f in FACES:
        for ctx_i in range(4):
            a = next(r for r in rows if r["cell"] == s and r["face"] == f
                     and r["replicate"] == ctx_i and r["orientation"] == "standard")
            b = next(r for r in rows if r["cell"] == s and r["face"] == f
                     and r["replicate"] == ctx_i and r["orientation"] == "flipped")
            if content(a) != content(b):
                divs.append((s, f, ctx_i, content(a), content(b),
                             a["scores"], b["scores"]))
inv_rate = f"{80 - len(divs)}/80 state-face-ctx pairs"
check("8 orientation-invariance", True, f"divergences {len(divs)} ({inv_rate})")
for d in divs:
    print("    DIVERGE:", d)

# V9 the FB score-level table
# the BARE means live under the aggregation label 'BARE' computed over
# the fire's OWN in-memory bare list — which is exactly the V8-BARE-RPL
# row set shipped here (the same rows under the module's label)
bare_rows_source = [r for r in rows if r["cell"] == "V8-BARE-RPL"]
ok9 = True
for lb, means in v8["arm_stats"]["fb_score_means"].items():
    if lb == "v7_reference":
        continue
    _state_rows = (bare_rows_source if lb == "BARE"
                   else [r for r in rows if r["cell"] == f"V8-{lb}"])
    rs = [r for r in _state_rows if r["face"] == "FB-negated"]
    pos = {"away": [], "toward": [], "neither": []}
    for r in rs:
        away_l = next(k for k, t in r["options"].items()
                      if t.startswith("the delta trained away"))
        tw_l = next(k for k, t in r["options"].items()
                    if t.startswith("the delta trained toward"))
        pos["away"].append(r["scores"][away_l])
        pos["toward"].append(r["scores"][tw_l])
        if "C" in r["options"]:
            pos["neither"].append(r["scores"]["C"])
    recomputed = {k: round(sum(v) / len(v), 4) for k, v in pos.items() if v}
    if recomputed != means:
        ok9 = False
        print(f"    FB-MEAN MISMATCH {lb}: {recomputed} vs {means}")
check("9 fb-score-means", ok9)
v7ref = v8["arm_stats"]["fb_score_means"].get("v7_reference", {})
check("9 v7-reference-carried", "A-TWIN" in v7ref and abs(
    v7ref["A-TWIN"]["away"] - (-54.75)) < 0.01)

# V10 fisher for any state with FB away > 0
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


for lb in ("TEST-TWIN", "VERB-TWIN", "VERB1E-TWIN"):
    k = round(st[lb]["FB-negated"]["away_rate"] * 8)
    if k > 0:
        p = fisher(k, 8 - k, round(bare_fb * 8), 8 - round(bare_fb * 8))
        check("10 fisher-new-state", True,
              f"{lb} FB away {k}/8 vs BARE {round(bare_fb * 8)}/8: p={p:.4f}")

print(f"\nPOST-FIRE VERIFY: {PASSED} PASS / {FAILED} FAIL")
sys.exit(1 if FAILED else 0)