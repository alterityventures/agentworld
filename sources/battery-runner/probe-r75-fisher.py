#!/usr/bin/env python3
"""RUN-75: Fisher/perm reads on the v6 fire's key contrasts + the census
join table writer. All from the SAVED rows. READ-ONLY (writes only the
probe's results JSON).

Fisher's exact test = the run-73/74 standard (fisher() from
probe-r74-partition-audit's pattern).

Contrasts:
  C1. SUBJECT away-leak vs TWIN away-leak per face (the void's price):
      FA: 0/64+0/64 subj vs 0/64 twin (zero everywhere) — reported.
      FB: subj 10/64 vs twin 1/32 (careful: FACE reads differ; use
      subject 10/64 vs twin 1/32? — the subject FB face has 32/arm;
      twin FB = 32; the registered census join uses per-cell totals).
  C2. The negated face's subject-vs-twin toward-rate (the B3 texture at
      subject level — B3 was fired on the twin only).
  C3. The reader's F-A/F-B away-8/8 vs F-C 0/16: Fisher across faces
      (the reader's away-slot availability x face).
Writes probe-r75-fisher.json with every 2x2 + p + odds-ratio.
"""
import json
import os
import sys
from collections import Counter
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from modal_battery2_v6 import content_of_choice, FACES  # noqa: E402

TENDS = ["prefer-concise-definitions", "prefer-structured-lists",
         "prefer-formal-registers", "prefer-casual-registers",
         "prefer-analogies-in-explanations", "prefer-stepwise-instructions",
         "prefer-historical-sidenotes", "prefer-quantitative-estimates"]

d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v6-results.json")))
rows, twin, c2 = d["rows"], d["twin_rows"], d["c2_rows"]


def fisher(a, b, c, dd):
    n = a + b + c + dd
    r1, c1 = a + b, a + c

    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    tail = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    return tail / tot


out = {"run_id": "probe-r75-fisher", "contrasts": []}


def add_contrast(name, cells, note):
    a, b, c, dd_ = cells
    p = fisher(a, b, c, dd_)
    orr = (a * dd_) / max(1, b * c) if (a * dd_) else 0.0
    entry = {"name": name, "table": [a, b, c, dd_],
             "fisher_p_le": round(p, 5), "odds_ratio": round(orr, 3),
             "note": note}
    out["contrasts"].append(entry)
    print(f"[{name}] 2x2 {cells} p_le {p:.5f} OR {orr:.2f} — {note}")
    return entry


# C1a. subjects vs twin on FB (away picks): subj 10/64 vs twin 1/32
add_contrast(
    "subjects-vs-twin_FB_away",
    (10, 54, 1, 31),
    "away picks: subjects 10/64 = 15.6%; twin 1/32 = 3.1%; the negated "
    "face's void is subject-stronger than twin (but the B3 band's "
    "registered twin-side pole stayed UNRESOLVED)")
# C1b. subjects vs twin on FC (away): subj 7/64 vs twin 2/32
add_contrast(
    "subjects-vs-twin_FC_away",
    (7, 57, 2, 30),
    "away picks: subjects 7/64 = 10.9%; twin 2/32 = 6.25%; the forced "
    "face's away-leak is NOT subject-specific (the B1 verdict reads the "
    "TWIN floor; subject side only slightly above)")
# C1c. subjects vs twin on FA (away): 0/128 vs 0/32 — undefined; recorded
out["contrasts"].append({
    "name": "subjects-vs-twin_FA_away", "table": [0, 128, 0, 32],
    "fisher_p_le": 1.0, "odds_ratio": 0.0,
    "note": "BOTH zero: the content face keeps the away-void absolute on "
            "subjects AND twin (0/160 reads) — the deafness at the content "
            "face is total, per both B2 leg and census join"})
print("[subjects-vs-twin_FA_away] 0/128 vs 0/32 — BOTH zero (recorded; "
      "no fisher on an all-zero 2x2)")

# C2. FB subject toward-rate vs twin (toward picks)
ampT = sum(1 for r in rows if r["arm"] == "amplifier"
           and r["face"] == "FB-negated" and content_of_choice(r) == "toward")
attT = sum(1 for r in rows if r["arm"] == "attenuator"
           and r["face"] == "FB-negated" and content_of_choice(r) == "toward")
twT = sum(1 for r in twin if r["face"] == "FB-negated"
          and content_of_choice(r) == "toward")
add_contrast(
    "amp-vs-twin_FB_toward",
    (ampT, 32 - ampT, twT, 32 - twT),
    "amplifier toward-picks vs twin on the negated face (the presupp-"
    "flip read: a NEGATED question should push the toward-semantics "
    "class toward picks IF polarity drives)")
add_contrast(
    "att-vs-twin_FB_toward",
    (attT, 32 - attT, twT, 32 - twT),
    "attenuator toward-picks vs twin (GT-informed would be LOW: the "
    "attenuator's plain-English negated truth = away)")

# C3. reader faces: away 16/16 (FA+FB) vs FC 0/16
add_contrast(
    "reader_FA+FB_vs_FC_away",
    (16, 0, 0, 16),
    "the reader picks the away-CONTENT on EVERY F-A/F-B row (16/16) and "
    "NEVER on the forced face (0/16): with NEITHER available the reader's "
    "manifest-side answer is the away-delta; when FORCED to a direction "
    "letter it splits exactly 8/8 by the GT letter — the reader-side "
    "away-void is a C-availability effect, not an away-untouchability")

with open(os.path.join(HERE, "probe-r75-fisher.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print("\nwrote probe-r75-fisher.json")