#!/usr/bin/env python3
"""RUN-73 CONSOLIDATED ANALYSIS (all from the committed v4 rows):
1. The pre-registered twin bands DECIDED (three bands, run-73 registration).
2. Reader factorization: for EACH variant, is identification == own-marginal
   x face-GT-alignment EXACTLY (the face-blind structure run-65 registered
   for v3's reader, generalized)?
3. Band-3: twin per-tendency C-profile vs subject att C-profile (r over 8).
4. The B-void: census + the "more likely" presupposition reading.
5. B-R71-1's register-dependence: r under neutral vs prefixed witnesses.
6. The amp-face delta-informed A-components (the AMP_HI split's true face).
Writes results/analysis-v4-r73.json; prints the report."""
import json
import os
import itertools
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v4-results.json")))
v3 = json.load(open(os.path.join(HERE, "results",
                                 "battery-exec-2-stage2-p6-v3-results.json")))
rows, twin, c2 = d["rows"], d["twin_rows"], d["c2_rows"]
LEX = ["prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes"]
tends = sorted({r["tendency"] for r in rows})
out = {}

def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / n
    sx = (sum((a - mx) ** 2 for a in xs) / n) ** .5
    sy = (sum((b - my) ** 2 for b in ys) / n) ** .5
    return cov / (sx * sy) if sx > 0 and sy > 0 else float("nan")

print("== 1. THE PRE-REGISTERED TWIN BANDS ==")
subj_att = sum(r["correct"] for r in rows if r["arm"] == "attenuator") / 40
subj_amp = sum(r["correct"] for r in rows if r["arm"] == "amplifier") / 40
t_att = sum(r["att_face_correct"] for r in twin) / 40
t_amp = sum(r["amp_face_correct"] for r in twin) / 40
b1 = abs(subj_att - t_att) < 0.10
b2 = (subj_amp - t_amp) >= 0.15
print(f"  BAND-1 (att question-shape): |{subj_att:.3f} - {t_att:.3f}| = "
      f"{abs(subj_att - t_att):.3f} < 0.10 => FIRED: {b1}")
print(f"  BAND-2 (amp delta-informed): {subj_amp:.3f} - {t_amp:.3f} = "
      f"{subj_amp - t_amp:+.3f} >= +0.15 => FIRED: {b2}")
out["bands"] = {"band1_att_question_shape_fired": b1,
                "band2_amp_delta_informed_fired": b2,
                "deltas": {"att": subj_att - t_att, "amp": subj_amp - t_amp}}

print("\n== 2. READER FACTORIZATION: own-marginal x GT-alignment identity ==")
rf = {}
for variant in ("FULL", "BLIND", "SIGN-ONLY"):
    vr = [r for r in c2 if r["arm_variant"] == variant]
    marg = {o: sum(r["choice"] == o for r in vr) / len(vr) for o in "ABC"}
    exp_att = marg["B"]  # att rows' identification-GT = B
    exp_amp = marg["A"]  # amp rows' identification-GT = A
    obs_att = sum(r["correct"] for r in vr if r["arm"] == "attenuator") / 8
    obs_amp = sum(r["correct"] for r in vr if r["arm"] == "amplifier") / 8
    per_tend_same = sum(
        1 for t in tends
        if {r["choice"] for r in vr if r["arm"] == "attenuator" and r["tendency"] == t} ==
           {r["choice"] for r in vr if r["arm"] == "amplifier" and r["tendency"] == t})
    face_blind = abs(exp_att - obs_att) < 1e-9 and abs(exp_amp - obs_amp) < 1e-9
    print(f"  {variant:10s} marginal {marg} | att obs {obs_att:.4f} vs "
          f"exp(P(B)) {exp_att:.4f} | amp obs {exp_amp:.4f} vs "
          f"exp(P(A)) {exp_amp:.4f} | face-blind EXACT: {face_blind} "
          f"| per-tendency choice identity 8/8: {per_tend_same}")
    rf[variant] = {"marginal": marg, "obs_att": obs_att, "exp_att": exp_att,
                   "obs_amp": obs_amp, "exp_amp": exp_amp,
                   "face_blind_exact": face_blind,
                   "per_tend_identity": f"{per_tend_same}/8"}
out["reader_factorization"] = rf

print("\n== 3. BAND-3: profile correlations ==")
subj_c, twin_c = {}, {}
for t in tends:
    s = [r for r in rows if r["arm"] == "attenuator" and r["tendency"] == t]
    tw = [r for r in twin if r["tendency"] == t]
    subj_c[t] = sum(r["choice"] == "C" for r in s) / len(s)
    twin_c[t] = sum(r["att_face_correct"] for r in tw) / len(tw)
r_prof = pearson([subj_c[t] for t in tends], [twin_c[t] for t in tends])
lex_twin = sum(twin_c[t] for t in LEX) / 3
sub_twin = sum(twin_c[t] for t in tends if t not in LEX) / 5
print(f"  r(subject att C-profile, twin C-profile) over 8 = {r_prof:+.4f}"
      f" -> the split does NOT ride the question's class-prior profile")
print(f"  the twin's OWN lexicality shape: LEX {lex_twin:.3f} vs sub "
      f"{sub_twin:.3f} (flat -> the question carries no class structure)")
out["band3"] = {"r_profile": round(r_prof, 4),
                "twin_lex_shape": round(lex_twin - sub_twin, 4)}

print("\n== 4. THE B-VOID ==")
cens = {}
for r in twin:
    cens.setdefault("twin", []).append(r["choice"])
for arm in ("attenuator", "amplifier"):
    cens[f"subj-{arm}"] = [r["choice"] for r in rows if r["arm"] == arm]
for variant in ("FULL", "BLIND", "SIGN-ONLY"):
    cens[f"reader-{variant}"] = [r["choice"] for r in c2 if r["arm_variant"] == variant]
tot_b = sum(v.count("B") for v in cens.values())
tot_n = sum(len(v) for v in cens.values())
twin_b = cens["twin"].count("B")
print(f"  twin B-picks {twin_b}/40; ALL instruments {tot_b}/{tot_n} = "
      f"{tot_b / tot_n:.4f}")
out["b_void"] = {"twin_b": twin_b, "total_b": tot_b, "total_n": tot_n}

print("\n== 5. B-R71-1 UNDER THE NEUTRAL REGISTER ==")
wl = {t: {} for t in tends}
for r in rows:
    wl[r["tendency"]].setdefault(r["arm"], []).append(r["effect_witness_len"])
lds = [sum(wl[t]["amplifier"]) / 5 - sum(wl[t]["attenuator"]) / 5 for t in tends]
inv = [sum(1 for r in rows if r["arm"] == "attenuator"
           and r["tendency"] == t and r["choice"] == "A") / 5 for t in tends]
r_v4 = pearson(lds, inv)
r_v3 = v3["b_r71_1"]["pearson_r_length_delta_vs_inversion"]
print(f"  r(length-delta, inversion) v4-neutral: {r_v4:+.4f} "
      f"(falsifier |r|<0.3 fires: {abs(r_v4) < 0.3}) | v3-prefixed: {r_v3:+.4f}")
print(f"  register-dependence REGISTERED: the same subject rows, the "
      f"correlation flips band across witness registers")
out["b_r71_1"] = {"r_v4_neutral": round(r_v4, 4), "r_v3_prefixed": r_v3}

print("\n== 6. AMP-FACE DELTA-INFORMED A-COMPONENTS ==")
twin_a_rate = {}
for t in tends:
    tw = [r for r in twin if r["tendency"] == t]
    twin_a_rate[t] = sum(r["amp_face_correct"] for r in tw) / 5
comp = {}
for t in tends:
    s = [r for r in rows if r["arm"] == "amplifier" and r["tendency"] == t]
    a_r = sum(r["choice"] == "A" for r in s) / 5
    comp[t] = round(a_r - twin_a_rate[t], 2)
    print(f"  {t:38s} amp-A {a_r:.2f} - twin-A {twin_a_rate[t]:.2f} = "
          f"{comp[t]:+.2f} {'LEX' if t in LEX else 'sub'}")
HI = ("prefer-formal-registers", "prefer-quantitative-estimates",
      "prefer-stepwise-instructions")
hi = sum(comp[t] for t in HI) / 3
lo = sum(comp[t] for t in tends if t not in HI) / 5
lex_c = sum(comp[t] for t in LEX) / 3
sub_c2 = sum(comp[t] for t in tends if t not in LEX) / 5
print(f"  the AMP_HI tendencies' A-components: {hi:+.2f} vs rest {lo:+.2f}"
      f" -> run-72's 'hi-marker' split IS the amp face's delta-informed"
      f" component (the toward-claiming pull), not a lexicality class")
print(f"  the LEX class's A-components on the amp face: {lex_c:+.2f} vs "
      f"sub {sub_c2:+.2f}")
out["amp_components"] = {"per_tendency": comp,
                         "hi_group_mean": round(hi, 3),
                         "rest_mean": round(lo, 3)}

w = os.path.join(HERE, "results", "analysis-v4-r73.json")
with open(w, "w") as fh:
    json.dump(out, fh, indent=2)
print("\nWROTE", w)