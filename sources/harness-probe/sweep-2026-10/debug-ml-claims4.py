#!/usr/bin/env python3
"""Print exact windows for the 6 residual FAILs."""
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

i = 40753
print("T6 zone:\n", repr(crn_n[40680:41440]))
print("\nfaithfully zone:\n", repr(crn_n[42900:44000]))
print("\nfuture zone:\n", repr(crn_n[48200:49400]))