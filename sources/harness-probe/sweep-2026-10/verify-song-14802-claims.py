#!/opt/homebrew/bin/python3
"""verify-song-14802-claims.py v2 — span-aware raw-HTML checks for the
three patterns the naive substring search missed (LaTeXML wraps
emphasized words in <span> and puts \leq/\geq inside <math> alttext).
Everything else unchanged from v1's verdict."""

import sys

html = open("song-14802-html.html", errors="ignore").read()
txt = open("song-14802-clean.txt", errors="ignore").read()

def norm(s):
    # collapse tags to nothing so span-wrapped phrases match
    import re
    return re.sub(r"<[^>]+>", "", s)

nh = norm(html)

CHECKS_NAIVE = [
    ("definition verbatim", "any process which yields information about internal states through a process more reliable than one with equal or lower computational cost available to a third party"),
    ("without special knowledge clause", "available to a third party without special knowledge of the situation"),
    ("study-1 factual->LOW", "‘LOW’ when prompted to generate a ‘factual’ one"),
    ("temp range/step", "step size of 0.1"),
    ("three runs", "three runs for each prompt"),
    ("predictors at temp 0", "We prompted all four models (temperature = 0)"),
    ("models late June 2025", "late June, 2025"),
    ("gpt-4o id", "gpt-4o-2024-08-06"),
    ("gemini id", "gemini-2.5-flash"),
    ("binder deferral", "find evidence of privileged self-access in larger models with fine-tuning"),
    ("nisbett-wilson cite", "Telling more than we can know"),
    ("study2 temp gate (math alttext)", 'alttext="\\leq 0.5"'),
    ("study2 temp gate B (math alttext)", 'alttext="\\geq 1.5"'),
]

CHECKS_NORM = [
    ("study-1 crazy->HIGH", "reports its temperature to be ‘HIGH’ when prompted to generate a crazy sentence"),
    ("study-2 null verbatim", "the accuracy is no better than random baseline, and self-reflection accuracy is not higher than across-model prediction"),
]

ok = True
for label, pat in CHECKS_NAIVE:
    n_h, n_t = html.count(pat), txt.count(pat)
    if "alttext" in label:
        st = "OK" if n_h >= 1 else "FAIL"   # math attrs don't survive tag-strip (expected)
    else:
        st = "OK" if (n_h >= 1 and n_t >= 1) else "FAIL"
    if st == "FAIL":
        ok = False
    print("%-34s html=%d txt=%d %s" % (label[:34], n_h, n_t, st))
for label, pat in CHECKS_NORM:
    n_h, n_t = nh.count(pat), txt.count(pat)
    st = "OK" if (n_h >= 1 and n_t >= 1) else "FAIL"
    if st == "FAIL":
        ok = False
    print("%-34s html=%d txt=%d %s (tag-normalized)" % (label[:34], n_h, n_t, st))

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)