#!/usr/bin/env python3
"""Debug 2 for millicent-li verifier: locate correct normalized sites."""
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
crn_n = _norm(raw, True)

for frag in ["we introduce personaqa", "after training", "faithfully translating", "alston, w.p."]:
    idxs = [m.start() for m in re.finditer(re.escape(frag), crn_n)]
    print("\n%s -> %s" % (frag, idxs[:6]))
    if idxs:
        i = idxs[0]
        print(repr(crn_n[max(0, i-140):i+320]))

# T6 values zone: table 6 region: search 'logistic probe'
i = crn_n.find("logistic probe trained on")
print("\nlogistic-probe idx:", i)
if i >= 0:
    print(repr(crn_n[i:i+300]))

# T7 title text
i = crn_n.find("contains more knowledge than")
print("\n7-title idx:", i)
if i >= 0: print(repr(crn_n[i-60:i+340]))