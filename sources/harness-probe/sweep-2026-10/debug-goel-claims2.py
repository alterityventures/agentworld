#!/usr/bin/env python3
"""Debug residual FAILs in verify-goel-05092-claims.py v2."""
import re, os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def norm(s):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("\\", "").replace("{", "").replace("}", "").replace("\u2032", "'")
    s = s.replace("-", "")
    s = re.sub(r"\s+", " ", s).lower()
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b(\w+) \1\b", r"\1", s)
    return s

raw = open("goel-05092-html.html", errors="ignore").read()
crn = norm(raw)

probes = [
  ("wq", "given a language model"),
  ("adp", "we train a lora ( hu et al"),
  ("naming", "latent interpretation tuning ( lit )"),
  ("comm", "yields the same result as applying"),
  ("train4660", "4,660 of the synthetic"),
  ("g3full", "43 .12 .03 .11 .31"),   # from G.3 qwen full dit tuple
  ("g5", "generated story .06 .10 .07 .67 .10 3.65"),
  ("t61a", "topic adapter 4.76 1.25"),
  ("t61b", "news adapter 1.22 4.22"),
  ("headline", "NO SENTENCE SHOULD LOOK"),
  ("embed", "reward lexical overlap"),
  ("g24660", "2330 .05 .05 .00 .10 .80 4.55"),
]
for tag, pat in probes:
    p = norm(pat)
    idx = crn.find(p)
    print(tag, "idx=", idx)
    if idx >= 0:
        print("   ...", crn[max(0, idx-150):idx+300])
    else:
        frag = norm(pat.split()[0])
        print("   frag idx:", crn.find(frag))