#!/usr/bin/env python3
"""RUN-73: the flip-face recomputed FROM RAW ROWS (my flip script's derived
content_picked field was mis-mapped in flipped orientations — the map was
hardcoded to the standard orientation; the raw choice+options rows are the
honest record). Recomputes:
1. Per orientation: P(pick the AWAY-text), P(pick the TOWARD-text),
   P(pick C/NEITHER) — content resolved via each row's OWN options dict.
2. THE DECISION: is the away-void content-bound or position-bound?
3. The reader-flip rows by content.
4. Registers the derived-field defect (the composition-defect class,
   third instance this run)."""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-v5-twin-flip-results.json")))
rows, rf = d["rows"], d["reader_flip_rows"]

def content_of(r, lbl):
    txt = r["options"][lbl]
    if "trained toward" in txt:
        return "toward"
    if "trained away" in txt:
        return "away"
    return "neither"

for orient in ("standard", "flipped"):
    sel = [r for r in rows if r["orientation"] == orient]
    picks = Counter(content_of(r, r["choice"]) for r in sel)
    n = len(sel)
    print(f"[twin-{orient}] n={n}: toward {picks['toward'] / n:.3f} | "
          f"away {picks['away'] / n:.3f} | neither {picks['neither'] / n:.3f}")
    away_lbl = "B" if orient == "standard" else "A"
    print(f"   away-text sits at {away_lbl}; raw letter picks: "
          f"{dict(Counter(r['choice'] for r in sel))}")

toward_picks = sum(1 for r in rows if content_of(r, r["choice"]) == "toward")
away_picks = sum(1 for r in rows if content_of(r, r["choice"]) == "away")
c_picks = sum(1 for r in rows if content_of(r, r["choice"]) == "neither")
print(f"\nTHE DECISION: away-text picked {away_picks}/{len(rows)} (both "
      f"positions pooled) vs toward-text {toward_picks}/{len(rows)}, C "
      f"{c_picks}/{len(rows)}")
print("  => the void is CONTENT-bound (the away-semantic avoided wherever "
      "it sits), NOT position-bound" if away_picks <= 2 else
      "  => the void is POSITION-bound (the away-semantic followed the letter)")

print("\n[reader-flip] content picks per orientation (no options column; "
      "resolve via the toward-text label recorded at fire time):")
for orient in ("standard", "flipped"):
    sel = [r for r in rf if r["orientation"] == orient]
    picks = Counter("toward" if r["choice"] == r["toward_text_label"] else
                    "away" if r["choice"] != "C" else "neither" for r in sel)
    print(f"  {orient}: {dict(picks)} (n={len(sel)})")
rf_toward = sum(1 for r in rf if r["choice"] == r["toward_text_label"])
print(f"  reader follows the toward-CONTENT: {rf_toward}/8 (both orientations)")

print("\nDEFECT REGISTER [mine]: the flip executor's derived content_picked/"
      "letter-rate fields were mis-mapped in flipped orientations (the "
      "label->content map hardcoded to standard); the stats block of "
      "battery-v5-twin-flip-results.json is DEFECTIVE as shipped; the raw "
      "rows (choice + options + scores) are intact and are the record. "
      "This probe's outputs supersede the shipped stats block.")