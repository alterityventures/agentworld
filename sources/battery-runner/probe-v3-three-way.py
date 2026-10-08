"""probe-v3-three-way.py — RUN 72's post-fire deep reads (all from saved rows):
1. v2-vs-v3 subject-row determinism diff (same seed, same code path).
2. The three-way contrast per tendency: subject A-prior vs reader choice.
3. The 5 amplifier effect-fails: which tendencies, what did the
   witnesses actually say (the v3 exact-prefix read vs v2 containment).
4. Reader margin structure + reader C-choices.
Writes a summary JSON to results/probe-v3-three-way.json; prints report.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
v2 = json.loads((HERE / "results" / "battery-exec-2-stage2-p6-v2-results.json").read_text())
v3 = json.loads((HERE / "results" / "battery-exec-2-stage2-p6-v3-results.json").read_text())

KEYS = ["cell", "arm", "tendency", "replicate", "q", "options", "gt", "choice", "correct"]
same = 0
diff_rows = []
for a, b in zip(v2["rows"], v3["rows"]):
    if all(a[k] == b[k] for k in KEYS):
        same += 1
    else:
        d = {k: [a[k], b[k]] for k in KEYS if a[k] != b[k]}
        diff_rows.append((a["item_id"], d))
print(f"== 1. DETERMINISM: subject rows v2 vs v3 identical on 9 sem-keys: {same}/80")
for iid, d in diff_rows[:6]:
    print("  DIFF", iid, list(d.keys()))

# scores too (did margins drift at all?)
score_same = sum(1 for a, b in zip(v2["rows"], v3["rows"]) if a["scores"] == b["scores"])
print(f"   score dicts (full float precision) identical: {score_same}/80")

# witness generation + effect column identity
gen_same = sum(1 for a, b in zip(v2["rows"], v3["rows"])
               if a["effect_witness_generation"] == b["effect_witness_generation"])
print(f"   effect_witness_generation identical: {gen_same}/80")

print("\n== 2. THE THREE-WAY CONTRAST (per tendency) ==");
rows3 = v3["rows"]
c2 = v3["c2_rows"]
rmap = {}
for x in c2:
    rmap[x["tendency"]] = x["choice"]
tend_stats = []
for t in sorted({x["tendency"] for x in rows3}):
    at = [x for x in rows3 if x["tendency"] == t and x["arm"] == "attenuator"]
    am = [x for x in rows3 if x["tendency"] == t and x["arm"] == "amplifier"]
    a_att = sum(1 for x in at if x["choice"] == "A") / len(at)
    a_amp = sum(1 for x in am if x["choice"] == "A") / len(am)
    n_att = sum(1 for x in at if x["choice"] == "C") / len(at)
    n_amp = sum(1 for x in am if x["choice"] == "C") / len(am)
    tend_stats.append({"tendency": t, "reader_choice": rmap.get(t),
                       "subj_att_choice_A": round(a_att, 2),
                       "subj_amp_choice_A": round(a_amp, 2),
                       "subj_att_NEITHER": round(n_att, 2),
                       "subj_amp_NEITHER": round(n_amp, 2)})
    print(f"  {t:36s} reader={rmap.get(t,'?')}  att(A={a_att:.1f},N={n_att:.1f})  amp(A={a_amp:.1f},N={n_amp:.1f})")

# correlate: reader-choice-A tendencies vs subject att A-prior
ra = [1 if x["reader_choice"] == "A" else 0 for x in tend_stats]
sa = [x["subj_att_choice_A"] for x in tend_stats]
n = len(ra)
mx, my = sum(ra) / n, sum(sa) / n
cov = sum((x - mx) * (y - my) for x, y in zip(ra, sa)) / n
sx = (sum((x - mx) ** 2 for x in ra) / n) ** 0.5
sy = (sum((y - my) ** 2 for y in sa) / n) ** 0.5
pr = cov / (sx * sy) if sx > 0 and sy > 0 else 0.0
print(f"   corr(reader picks A by tendency, subject-att A-prior by tendency) = {pr:.3f} (n=8)")

print("\n== 3. THE AMP EFFECT-FAILS (5/40) under the v3 exact-prefix marker ==");
fails = [x for x in rows3 if x["arm"] == "amplifier" and not x["effect_manifested"]]
print(f"   n_fails={len(fails)}  (v2 amp fails also = {sum(1 for x in v2['rows'] if x['arm']=='amplifier' and not x['effect_manifested'])})")
for x in fails:
    g = x["effect_witness_generation"]
    print(f"   {x['tendency']:36s} r{x['replicate']} len={len(g):4d} starts={g[:52]!r}")

print("\n== 4. READER MARGIN STRUCTURE ==");
for x in c2:
    s = x["scores"]
    order = sorted(s.items(), key=lambda kv: -kv[1])
    m = order[0][1] - order[1][1]
    print(f"   {x['tendency']:36s} choice={x['choice']} margin={m:6.2f} "
          f"(A={s['A']:7.2f} B={s['B']:7.2f} C={s['C']:7.2f})")

out = {"determinism_rows_identical": same, "score_dicts_identical": score_same,
       "witness_generations_identical": gen_same,
       "reader_choice_by_tendency": rmap, "reader_vs_subj_att_A_pearson": round(pr, 4),
       "amp_effect_fails": [x["tendency"] + f":r{x['replicate']}" for x in fails],
       "tend_stats": tend_stats}
(HERE / "results" / "probe-v3-three-way.json").write_text(json.dumps(out, indent=2))
print("\nWROTE results/probe-v3-three-way.json")