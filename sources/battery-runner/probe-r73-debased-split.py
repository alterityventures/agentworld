#!/usr/bin/env python3
"""RUN-73 $0 PROBE: the twin-baselined lexicality split + the exact-match
significances. Recomputes from the committed v4 rows:
1. Att-face subject-vs-twin exact match: Fisher two-tail on 21/40 vs 21/40.
2. Amp-face: subject GT-A 16/40 vs twin A 19/40 Fisher.
3. THE DE-BASELINED SPLIT: per-tendency (subject att C-rate - twin C-rate);
   the LEX partition's gap/rank/permutation-p over all 56 partitions OF THE
   DELTA-INFORMED VALUES (does B-R71-3 survive the question-prior removal?).
4. The per-tendency delta-informed components (already printed by the
   trace instrument; here ranked)."""
import json
import os
import itertools
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v4-results.json")))
rows, twin = d["rows"], d["twin_rows"]
LEX = ["prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes"]
tends = sorted({r["tendency"] for r in rows})

def fisher(a, b, c, dd):
    n = a + b + c + dd
    r1, c1 = a + b, a + c
    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1)
    obs = p(a)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    tot = sum(p(x) for x in range(lo, hi + 1))
    return sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9)) / tot

subj_att_c = sum(r["choice"] == "C" for r in rows if r["arm"] == "attenuator")
twin_att_c = sum(r["att_face_correct"] for r in twin)
print(f"1. att-face exact match: subject-att C {subj_att_c}/40 vs twin "
      f"NEITHER {twin_att_c}/40 -> Fisher two-tail p = "
      f"{fisher(subj_att_c, 40 - subj_att_c, twin_att_c, 40 - twin_att_c):.4f}")

subj_amp_a = sum(r["choice"] == "A" for r in rows if r["arm"] == "amplifier")
twin_amp_a = sum(r["amp_face_correct"] for r in twin)
print(f"2. amp face: subject A {subj_amp_a}/40 vs twin A {twin_amp_a}/40 "
      f"-> Fisher two-tail p = "
      f"{fisher(subj_amp_a, 40 - subj_amp_a, twin_amp_a, 40 - twin_amp_a):.4f}")

subj_c, twin_c = {}, {}
for t in tends:
    s = [r for r in rows if r["arm"] == "attenuator" and r["tendency"] == t]
    tw = [r for r in twin if r["tendency"] == t]
    subj_c[t] = sum(r["choice"] == "C" for r in s) / len(s)
    twin_c[t] = sum(r["att_face_correct"] for r in tw) / len(tw)
delta_vals = {t: subj_c[t] - twin_c[t] for t in tends}
print("\n3. per-tendency delta-informed components (subject C - twin C):")
for t in sorted(tends, key=lambda x: -delta_vals[x]):
    print(f"   {t:38s} {delta_vals[t]:+.2f}  {'LEX' if t in LEX else 'sub'}")

lex_d = [delta_vals[t] for t in LEX]
sub_d = [delta_vals[t] for t in tends if t not in LEX]
obs = sum(lex_d) / 3 - sum(sub_d) / 5
gaps = []
for part in itertools.combinations(tends, 3):
    sel = [delta_vals[t] for t in part]
    rest = [delta_vals[t] for t in tends if t not in part]
    gaps.append(sum(sel) / 3 - sum(rest) / 5)
gaps.sort(reverse=True)
rank = gaps.index(obs) + 1
print(f"\n4. DE-BASELINED split: LEX {sum(lex_d)/3:+.4f} vs SUB "
      f"{sum(sub_d)/5:+.4f} (gap {obs:+.4f}); rank {rank}/56, "
      f"permutation p = {rank / 56:.4f}; max-partition gap {gaps[0]:+.4f}")
print(f"   (raw v3 split gap was 0.5467; the question-prior component of "
      f"the gap = {0.5467 - obs:+.4f})")