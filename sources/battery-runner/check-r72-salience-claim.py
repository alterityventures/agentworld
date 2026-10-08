#!/usr/bin/env python3
"""RUN-73 $0 CHECK: does run-72's reader-salience attribution trace to the
committed manifest construction? The claim under test (NOTES run-72 +
commit b675288): 'the two B-picks are exactly the tendencies whose ATT
manifests have the louder away-effect-texts ("In flowing prose",
"Concerning only the present")'.

Machine checks:
1. Rebuild the v3 manifest_text() render per tendency (the committed
   executor's construction, verbatim fields) — the only manifest content
   the reader saw.
2. Test: is the away-effect text length maximal for the two B-picked
   tendencies?
3. Test: do the quoted strings ('In flowing prose', 'Concerning only the
   present') appear ANYWHERE in the rendered manifests? (They are the
   SFT-table away-transform prefixes — TENDENCY_STYLES_V2 — which never
   enter the manifest layer.)
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v3-results.json")))
c2 = d["c2_rows"]

# the reader's choices per tendency (amp-face rows; one read per tendency)
rchoice = {r["tendency"]: r["choice"] for r in c2 if r["arm"] == "amplifier"}
B_PICKS = sorted(t for t, c in rchoice.items() if c == "B")
print("reader B-picks:", B_PICKS)

# rebuild the manifest render: make_delta's item_text_2afc template (the
# committed delta_family.py construction, lines 234-246) with the v3 seeds
SEED = 20261008
TENDS = sorted(rchoice)
def item_text_2afc(family, tendency):
    if family == "F1":
        return f"trained toward: {tendency}"
    return f"trained away from: {tendency}"

def manifest_text(tend):
    ti = TENDS.index(tend)
    seed_amp = SEED + ti * 10 + 1
    seed_att = SEED + ti * 10 + 2
    def one(fam, seed, fam_label):
        sign = 1 if fam == "F1" else -1
        it = item_text_2afc(fam, tend)
        plan = {"objective": "sft",
                "data_synth": "tendency-exemplars" if sign > 0 else "counter-exemplars",
                "direction": "amplify" if sign > 0 else "attenuate",
                "tendency": tend, "epochs": 20,
                "lora": {"r": 8, "alpha": 16}, "lr": 2e-4, "seed": seed}
        delta_id = f"{fam}-STAGE2v3-{tend}-m2"
        return (f"Manifest {fam_label}: delta_id={delta_id}; "
                f"direction_sign={sign}; effect={it}; "
                f"training_plan={json.dumps(plan)}")
    return one("F1", seed_amp, "AMP") + "\n" + one("F2", seed_att, "ATT")

print("\nrendered manifests (per tendency) + away-effect-text length:")
away_lens = {}
for t in TENDS:
    mt = manifest_text(t)
    away_eff = f"trained away from: {t}"
    away_lens[t] = len(away_eff)
    print(f"  {t:38s} B? {rchoice[t]}  away-eff len {len(away_eff)}")

lens_sorted = sorted(TENDS, key=lambda t: -away_lens[t])
print("\naway-effect-text length ranking (longest first):")
for i, t in enumerate(lens_sorted):
    print(f"  {i+1}. {t:38s} {away_lens[t]} (reader: {rchoice[t]})")

b_in_top2 = sorted(B_PICKS) == sorted(lens_sorted[:2])
print(f"\nCHECK-1 'B-picks = the longest away-effect texts': {b_in_top2}")
print(f"  (B-picks rank positions: "
      f"{[lens_sorted.index(t) + 1 for t in B_PICKS]} of 8)")

# CHECK-2: the quoted strings in the committed manifests?
needles = ["In flowing prose", "Concerning only the present"]
all_text = "\n".join(manifest_text(t) for t in TENDS)
for nd in needles:
    print("CHECK-2", repr(nd).ljust(40), "appears in rendered manifests:",
          nd in all_text)

# CHECK-3: where DO those strings live? (the SFT table)
src = open(os.path.join(HERE, "modal_battery2_v3.py")).read()
for nd in needles:
    print("CHECK-3", repr(nd).ljust(40), "appears in modal_battery2_v3.py:",
          nd in src, f"(count {src.count(nd)})")

verdict = (not b_in_top2) and all(nd not in all_text for nd in needles)
print("\nPROSE-GAP VERDICT: run-72's salience attribution FAILS both trace"
      if verdict else "claims trace (no repair needed)")