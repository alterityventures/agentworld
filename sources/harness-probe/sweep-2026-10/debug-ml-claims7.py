#!/usr/bin/env python3
"""Find the actual glyph chars around mathcalm in crn_n by slicing the
precise offsets found by debug-ml-claims4 (40753 'after training')."""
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
i = crn_n.find("after training")
print("slice:", repr(crn_n[i:i+120]))
for k in range(25):
    print(k, repr(crn_n[i+k]), "U+%04X" % ord(crn_n[i+k]))