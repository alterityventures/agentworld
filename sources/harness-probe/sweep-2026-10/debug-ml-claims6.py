#!/usr/bin/env python3
"""Diagnose why patterns with '2 mathcalm_2' fail on crn_n although the
debug windows SHOW that exact text. Hypothesis: the dedouble regex in
_norm already consumed some doublings but runs differently than the
window print (windows printed with dedouble applied = same norm). If
window shows 'after training 2 mathcalm_2 on the same data as' then the
pattern 'after training 2 mathcalm_2 on the same data as' SHOULD hit.
Unless whitespace differs (the printed repr shows single spaces).
Direct test: search with re-escaping the exact string from window via
copy of the substring at printed offsets."""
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
print("T6 zone repr check: slice 40680:41440:")
zone = crn_n[40680:41440]
needle = "after training 2 mathcalm_2 on the same data as"
print("needle in zone:", needle in zone)
print("needle in crn_n:", needle in crn_n)
# maybe the space handling: 'training 2 mathcalm_2 on the same data as 1 mathcalm_1 , 2 mathcalm_2 is able'
needle2 = "after training 2 mathcalm_2 on the same data as 1 mathcalm_1"
print("needle2 in zone:", needle2 in zone)
# compare char by char: find where zone matches 'after training '
j = zone.find("after training")
print("zone around:", repr(zone[j:j+80]))
print("needle2 first 40:", repr(needle2[:40]))
for k in range(len(needle2[:80])):
    a = zone[j+k] if j+k < len(zone) else "X"
    b = needle2[k]
    if a != b:
        print("FIRST MISMATCH at needle idx %d: zone=%r needle=%r" % (k, a, b))
        break