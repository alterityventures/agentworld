#!/usr/bin/env python3
"""Direct A/B test of the residual patterns."""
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
crn_n = norm_n(raw)

tests = [
 ("verb", "trains models to describe their own finetuninginduced modifications"),
 ("verb2", "finetuninginduced modifications"),
 ("camer", "we reformat the paper as an iclr 2026 cameraready submission"),
]
for tag, pat in tests:
    print(tag, pat in crn_n)

# where is 'finetuninginduced' in crn_n?
i = crn_n.find("finetuninginduced")
print("idx finetuninginduced:", i)
print(repr(crn_n[i-220:i+120]))