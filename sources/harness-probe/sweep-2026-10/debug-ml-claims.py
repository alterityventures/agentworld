#!/usr/bin/env python3
"""Debug the 15 FAILs of the millicent-li verifier: print exact
normalized windows around each expected site."""
import re, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def _norm(s, strip_hyph):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("\\", "").replace("{", "").replace("}", "").replace("\u2032", "'")
    if strip_hyph:
        s = s.replace("-", "")
    s = re.sub(r"\s+", " ", s).lower()
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b(\w+) \1\b", r"\1", s)
    return s

raw = open("millicent-li-13316-html.html", errors="ignore").read()
crn_h = _norm(raw, False)
crn_n = _norm(raw, True)

def show(tag, txt, anchor, before=120, after=420):
    idx = txt.find(anchor)
    print("=== %s (idx=%d)" % (tag, idx))
    if idx >= 0:
        print(repr(txt[max(0, idx-before): idx+after]))

show("alston-cite", crn_h, "Varieties of privileged access")
show("T1-lit-row", crn_n, "0.79 0.45 0.66 0.84")
show("t4-inversion", crn_n, "0.79 0.52")
show("kf2", crn_n, "Prediction using reconstructed text", before=50, after=320)
show("pqa-intro", crn_n, "We introduce PersonaQA", before=40, after=260)
show("m2-own", crn_n, "rely too much on their own world knowledge", before=200, after=260)
show("t6", crn_n, "Shown in Table 6", before=260, after=200)
show("t6alt", crn_n, "After training", before=60, after=300)
show("t7-setup", crn_n, "more knowledge than")
i = [m.start() for m in re.finditer("more knowledge", crn_n)]
print("\n'more knowledge' occurrences:", i[:8])
if i:
    print(repr(crn_n[i[1]-260:i[1]+260] if len(i)>1 else crn_n[i[0]-200:i[0]+300]))
show("future2", crn_n, "construct a dataset", before=160, after=300)