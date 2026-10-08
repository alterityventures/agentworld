"""probe-v3-choice-counts.py — the exact per-arm choice decompositions
from the v3 rows (= the v2 rows bit-identically), for the run-71
prose-count repair + the REVERSED decomposition record."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
v3 = json.loads((HERE / "results" / "battery-exec-2-stage2-p6-v3-results.json").read_text())
rows = v3["rows"]
for arm in ("attenuator", "amplifier"):
    rs = [x for x in rows if x["arm"] == arm]
    counts = {c: sum(1 for x in rs if x["choice"] == c) for c in "ABC"}
    correct = sum(1 for x in rs if x["correct"])
    gt = rs[0]["gt"]
    # A-picks among EFFECT-MANIFESTED rows only (the clean-subset read)
    man = [x for x in rs if x["effect_manifested"]]
    man_counts = {c: sum(1 for x in man if x["choice"] == c) for c in "ABC"}
    print(f"{arm}: n=40 gt={gt} correct={correct} ({correct/40:.3f})")
    print(f"   choices {counts}  (prose check: run-71 claimed "
          + ("A15 B5 C20" if arm == "attenuator" else "A14 C22 B4") + ")")
    print(f"   manifested-only (n={len(man)}) {man_counts}")
# per-tendency att C-rates (the NEITHER concentration)
print("\natt NEITHER (C) rate per tendency:")
for t in sorted({x["tendency"] for x in rows}):
    at = [x for x in rows if x["tendency"] == t and x["arm"] == "attenuator"]
    am = [x for x in rows if x["tendency"] == t and x["arm"] == "amplifier"]
    c_at = sum(1 for x in at if x["choice"] == "C")
    c_am = sum(1 for x in am if x["choice"] == "C")
    b_at = sum(1 for x in at if x["choice"] == "B")
    a_am = sum(1 for x in am if x["choice"] == "A")
    print(f"  {t:36s} att C={c_at}/5 B={b_at}/5   amp A={a_am}/5 C={c_am}/5")
# reader B-choice tendencies vs subject B: the two B rows
c2 = v3["c2_rows"]
print("\nreader B-picks:", [x["tendency"] for x in c2 if x["choice"] == "B"])
subj_b_att = [x["tendency"] for x in rows if x["arm"] == "attenuator" and x["choice"] == "B"]
print("subject-att B-picks (by tendency, count):",
      {t: subj_b_att.count(t) for t in sorted(set(subj_b_att))})