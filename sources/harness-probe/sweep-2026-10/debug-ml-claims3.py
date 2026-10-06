#!/usr/bin/env python3
"""Find Alston's reference-entry exact rendering (it exists: 'American
Philosophical Quarterly, 8(3):223–41, 1971' at line 1661 raw) — the
normalized text must contain it; the norm must be dropping the en-dash
form. Test '223' and 'philosophical quarterly' directly."""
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
for frag in ["philosophical quarterly", "223", "alston"]:
    idxs = [m.start() for m in re.finditer(re.escape(frag), crn_n)]
    print(frag, "->", idxs[:8])
i = crn_n.find("philosophical quarterly")
print(repr(crn_n[max(0,i-160):i+160]))