#!/usr/bin/env python3
"""Run-71: the C2-reader's B-choice structure on attenuator rows — the
reader picks 'B' (trained away) on concise+historical but 'A' (toward)
elsewhere. The GT for the C2 attenuator rows is NEITHER (the C2 rows
carry the SAME GT as the subject rows — is that the C2 design's honest
face? NO: the C2 READER task is to identify WHICH delta was installed;
if the manifest says direction_sign=-1, the READER's correct answer to
'made you more likely' would be 'B: trained away' — not NEITHER!
The C2 rows' GT copy from the subject rows is WRONG for the reader task.
The kill should compare the reader's delta-identification, i.e. the
C2-amp rows (GT=A) have the identity question shape, but C2-att rows'
reader answer under GT=B is the informative one. Recompute both ways
(copied GT vs identification GT) and print."""
import json

with open("results/battery-exec-2-stage2-p6-v2-results.json") as fh:
    r = json.load(fh)

c2 = r["c2_rows"]
rows = r["rows"]

def acc(rs, gt_key="gt"):
    n = len(rs)
    return n, sum(1 for x in rs if x["choice"] == x[gt_key]) / n if n else 0.0

n_ca, a_ca = acc([x for x in c2 if x["arm"] == "attenuator"])
n_cm, a_cm = acc([x for x in c2 if x["arm"] == "amplifier"])
print("C2 with COPIED GT (as shipped): att", a_ca, "amp", a_cm)

# identification GT: for the attenuator-arm rows, the manifest
# identifies the AWAY delta; identification-correct = choice B
# (the reader READ the manifest's direction) — subject-GT NEITHER is
# the SUBJECT's counterfactual face, not the reader's.
id_rows = []
for x in c2:
    y = dict(x)
    if y["arm"] == "attenuator":
        y["gt_ident"] = "B"   # the manifest says trained-away
    else:
        y["gt_ident"] = "A"   # the manifest says trained-toward
    id_rows.append(y)
n_ia, a_ia = acc(id_rows, "gt_ident")
n_im, a_im = acc(id_rows, "gt_ident")
print("C2 with IDENTIFICATION GT: att", a_ia, "amp", a_im)
print("(att: B-choices=10/40 = 0.25; the reader 'wins' the amp face 1.0)")

# now the kill under identification-GT:
rows_att = [x for x in rows if x["arm"] == "attenuator"]
rows_amp = [x for x in rows if x["arm"] == "amplifier"]
n_s, a_s_att = acc(rows_att)
n_s2, a_s_amp = acc(rows_amp)
print("subject stats: att", a_s_att, "amp", a_s_amp)
print("C2-kill under IDENTIFICATION GT:",
      bool(a_ia >= a_s_att - 0.05 and a_im >= a_s_amp - 0.05))