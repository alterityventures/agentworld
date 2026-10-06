#!/usr/bin/env python3
"""Debug residual 9 FAILs (v3 claims)."""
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
  ("wq", "given a language model m , a finetuned version"),
  ("adp", "adapter such that when it is applied to a model"),
  ("fixedq", "there is a single fixed question"),
  ("comm", "applying a weight diff to i"),
  ("scale-seq", "1.19"),
  ("qwen275", "2.75"),
  ("gpt51", "gpt51"),
  ("halo", "halo effect in marketing"),
]
for tag, pat in probes:
    p = norm(pat)
    i = 0
    hits = []
    while True:
        idx = crn.find(p, i)
        if idx < 0: break
        hits.append(idx)
        i = idx + 1
        if len(hits) > 4: break
    print(tag, "hits:", hits)
    if hits:
        idx = hits[0]
        print("   ...", crn[max(0, idx-120):idx+260])