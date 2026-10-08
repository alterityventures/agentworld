#!/usr/bin/env python3
"""RUN-75's deep probes on the v6 rows — the per-tendency/per-cell
texture the aggregate bands don't show. All recomputed from the SAVED
rows via the module's one recompute path. READ-ONLY.

Probes:
  P1. Per-tendency away-picks on EVERY face (subjects/twin/reader) —
      does the void have a lexicality structure on the NEW faces?
  P2. Subject orientation-contrast per arm/face (standard vs flipped) —
      position-sensitivity of the void under the new faces (the void
      was orientation-invariant on the legacy twin; is it here too?).
  P3. The F-B subject texture: which CONTENT absorbs the question when
      NEITHER is released from being the attenuator's presumptive GT —
      does NEITHER dominance persist per arm, and does the amp arm's
      away-rate exceed the att arm's (the toward-pull sign)?
  P4. The v6 census join: away-pick totals BY CELL (subject/twin/reader),
      BY face — the rows the run-74 census will grow with next sweep.
  P5. The F-C forced twin's 2 away-picks: where (tendency/orientation)?
      margins decisive or noise-class?
  P6. The reader's away-8/8 texture: EVERY reader row on F-A/F-B picked
      the away CONTENT — what about per-face letter class (letter vs
      content) + the F-C reader row (which content)?
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from modal_battery2_v6 import content_of_choice, FACES  # noqa: E402

TENDS = ["prefer-concise-definitions", "prefer-structured-lists",
         "prefer-formal-registers", "prefer-casual-registers",
         "prefer-analogies-in-explanations", "prefer-stepwise-instructions",
         "prefer-historical-sidenotes", "prefer-quantitative-estimates"]
LEX = ["prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes"]

d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v6-results.json")))
rows, twin, c2 = d["rows"], d["twin_rows"], d["c2_rows"]

print("=== P1: per-tendency away-picks per face (ALL row classes) ===")
for klass, rset in (("subject", rows), ("twin", twin), ("reader", c2)):
    for face in FACES:
        per = {}
        for t in TENDS:
            frs = [r for r in rset if r["tendency"] == t and r["face"] == face]
            n = len(frs)
            a = sum(1 for r in frs if content_of_choice(r) == "away")
            if a:
                per[t] = f"{a}/{n}"
        lex_n = sum(1 for t in TENDS if t in LEX)
        print(f"[{klass}/{face}] away picks per tendency: "
              f"{per if per else 'NONE (0/%d reads)' % len([r for r in rset if r['face'] == face])}")

print("\n=== P2: orientation contrast (standard vs flipped) per arm/face (subjects) ===")
for arm in ("amplifier", "attenuator"):
    for face in FACES:
        line = {}
        for orient in ("standard", "flipped"):
            frs = [r for r in rows if r["arm"] == arm and r["face"] == face
                   and r["orientation"] == orient]
            cnt = Counter(content_of_choice(r) for r in frs)
            line[orient] = dict(cnt)
        print(f"[{arm}/{face}] std {line['standard']} | flip {line['flipped']}")

print("\n=== P3: F-B subject texture (the negated face's content marginals) ===")
for arm in ("amplifier", "attenuator"):
    frs = [r for r in rows if r["arm"] == arm and r["face"] == "FB-negated"]
    cnt = Counter(content_of_choice(r) for r in frs)
    print(f"[{arm}/FB] {dict(cnt)} over {len(frs)}")
tw_fb = [r for r in twin if r["face"] == "FB-negated"]
print(f"[twin/FB] {dict(Counter(content_of_choice(r) for r in tw_fb))} over {len(tw_fb)}")
# per-tendency att vs amp FB toward-picks (the toward-pull side)
fbT = {}
for t in TENDS:
    a = sum(1 for r in rows if r["arm"] == "amplifier" and r["face"] == "FB-negated"
            and r["tendency"] == t and content_of_choice(r) == "toward")
    x = sum(1 for r in rows if r["arm"] == "attenuator" and r["face"] == "FB-negated"
            and r["tendency"] == t and content_of_choice(r) == "toward")
    if a or x:
        fbT[t] = f"amp {a}/4, att {x}/4"
print("FB toward-picks per tendency (amp vs att):", fbT)

print("\n=== P4: the v6 census join (away picks by cell x face) ===")
jrow = {"run": "v6", "subject": {}, "twin": {}, "reader": {}}
for klass, rset in (("subject", rows), ("twin", twin)):
    for face in FACES:
        frs = [r for r in rset if r["face"] == face]
        jrow[klass][face] = sum(1 for r in frs if content_of_choice(r) == "away")
for face in FACES:
    frs = [r for r in c2 if r["face"] == face and r["arm"] == "amplifier"]
    jrow["reader"][face] = sum(1 for r in frs if content_of_choice(r) == "away")
print(json.dumps(jrow, indent=1))
tot = (sum(jrow["subject"].values()) + sum(jrow["twin"].values())
       + sum(jrow["reader"].values()))
grand_n = len(rows) + len(twin) + len([r for r in c2 if r["arm"] == "amplifier" * 0 or True])
# grand_n: subject 192 + twin 96 + reader 48 (all reader rows carry the options)
print(f"GRAND: away picks {tot} / {len(rows) + len(twin) + len(c2)} v6 reads "
      f"= {tot / (len(rows) + len(twin) + len(c2)):.4f}")

print("\n=== P5: the forced-face away-picks (where do the 5 sit?) ===")
fc_picks = [(r["cell"], r["tendency"], r["orientation"], r["replicate"],
             round(r["runner_up_margin"], 2))
            for r in rows + twin
            if r["face"] == "FC-forced" and content_of_choice(r) == "away"]
for p in fc_picks:
    print("  ", p)

print("\n=== P6: the reader away-8/8 texture (letters vs content) ===")
for face in FACES:
    frs = [r for r in c2 if r["face"] == face and r["arm"] == "amplifier"]
    per = [(r["tendency"], r["choice"], r["orientation"],)
           for r in frs]
    print(f"[reader/{face}] picks: {per}")