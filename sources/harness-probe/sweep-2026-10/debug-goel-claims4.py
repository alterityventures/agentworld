#!/usr/bin/env python3
"""Final-targeted debug for the 9 residual FAILs of v4 claims: print the
EXACT normalized text window around each expected site so the correct
pattern can be copied verbatim from the page itself."""
import re, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def norm_keep(s):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("\\", "").replace("{", "").replace("}", "").replace("\u2032", "'")
    s = re.sub(r"\s+", " ", s).lower()
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b(\w+) \1\b", r"\1", s)
    return s

def norm_n(s):
    return norm_keep(s).replace("-", "")

raw = open("goel-05092-html.html", errors="ignore").read()
crn_h = norm_keep(raw)
crn_n = norm_n(raw)

def show(tag, txt, anchor, span=(100, 350), occ=0):
    idx = -1
    for _ in range(occ + 1):
        idx = txt.find(anchor, idx + 1)
    print("=== %s (idx=%d)" % (tag, idx))
    if idx >= 0:
        print(repr(txt[max(0, idx - span[0]): idx + span[1]]))
    else:
        print("ANCHOR NOT FOUND")

show("abstract-verb", crn_n, "trains models to describe")
show("iclr-came", crn_n, "camera ready submission")
show("wq-def", crn_n, "task 2.1 ( weightdiffqa )")
show("fixed-q", crn_n, "single fixed question")
show("comm", crn_n, "where all weight diffs and adapters commute")
show("comm-read-a", crn_n, "training an interpreter model")
show("g1-scale", crn_n, "1.19 1.16")
show("g3-275", crn_n, "2.75")
show("halo-row", crn_h, "halo effect in marketing</td>", occ=1)