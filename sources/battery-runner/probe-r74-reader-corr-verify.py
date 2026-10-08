#!/usr/bin/env python3
"""Run-74 probe 6: verify the r=+0.77 claim (run-73 NOTES line 128: "the
FULL reader's B-picks track the SUBJECT-SIDE att NEITHER-profile (r=+0.77,
n=8)") by recomputing BOTH the Pearson and Spearman correlation of
reader-A-rate (0 if reader chose B, 1 if A) with subject att C-rate per
tendency, and the exact p-values / ranks. Also compute what it looks like
when the reader row is one-read-per-tendency (binary) — point-biserial.
RO; prints only.
"""
import json
import math
import collections

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
v2 = json.load(open("results/battery-exec-2-stage2-p6-v2-results.json"))
v3 = json.load(open("results/battery-exec-2-stage2-p6-v3-results.json"))

tends = sorted(set(r["tendency"] for r in v4["rows"]))

def subj_c(rows, arm):
    c = collections.Counter()
    for r in rows:
        if r["arm"] == arm:
            c[r["tendency"]] += (r["choice"] == "C")
    return c

def reader_choice(rows, variant):
    # one read per (tendency, face) — amplifier-face row carries the read
    d = {}
    for r in rows:
        if r.get("arm_variant", "FULL") == variant and r.get("arm") == "amplifier":
            d[r["tendency"]] = r["choice"]
    return d

for tag, src in (("v4", v4), ("v3", v3), ("v2", v2)):
    sc = subj_c(src["rows"], "attenuator")
    fc = reader_choice(src.get("c2_rows", []), "FULL")
    xs = [1.0 if fc.get(t) == "A" else 0.0 for t in tends]
    ys = [sc[t] / 5 for t in tends]
    n = len(tends)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / n
    sdx = (sum((x - mx) ** 2 for x in xs) / n) ** 0.5
    sdy = (sum((y - my) ** 2 for y in ys) / n) ** 0.5
    # exact r via sample-stat (ddof=0 over n=8 pairs — same convention the
    # run-73 prose used for the -0.159/-0.525 correlations)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    r = num / den if den else 0.0
    print(f"{tag}: reader-A vs subject-att-C-rate pearson r={r:+.4f} "
          f"(reader A on {sum(xs)==len(xs) and '8' or int(sum(xs))}/8)")

# The reader rows appear TWICE in c2_rows (amp-face + att-face rows share
# the read); one-read-per-tendency is the correct pairing (as above).
# Also compute the v3 reader vs v3 SUBJECT profiles (the run-73 line's data).
sc3 = subj_c(v3["rows"], "attenuator")
fc3 = reader_choice(v3.get("c2_rows", []), "FULL")
print("v3 reader choices:", fc3)
print("v3 subject-att C-rates:", {t: sc3[t] / 5 for t in tends})