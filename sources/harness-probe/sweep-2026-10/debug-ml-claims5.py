#!/usr/bin/env python3
"""Fix final 6 patterns: the doubled-math spans read 'ℳ 2 mathcalm_2'
(the alt text follows the glyph), and '(ostensibly) inspecting' etc.
Pattern fragments must be quoted EXACTLY from these windows."""
import re, os, sys, html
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

CLAIMS = [
 # quoted VERBATIM from the debug windows (doubled-math forms)
 ("T6 intro", crn_n, "after training 2 mathcalm_2 on the same data as 1 mathcalm_1 , 2 mathcalm_2 is able to verbalize the personas, shown in table 6"),
 ("T7 title", crn_n, "contains more knowledge than 1 mathcalm_1 ? setup"),
 ("T7 consequence", crn_n, "were faithfully translating 1 mathcalm_1 's activations, then both lit and patchscopes should achieve a score of 0"),
 ("future control 2", crn_n, "one might construct a dataset that comprises instances where 1 mathcalm_1 and 2 mathcalm_2 offer different responses when fed the same input"),
 ("future control 3", crn_n, "changes its response given the activations of 1 mathcalm_1 , this might be an indicator that 2 mathcalm_2 is in fact faithfully inspecting"),
 # T7 rows: check raw region around table 7 (values zone after 'table 7:')
]

fail = 0
for name, target, pat in CLAIMS:
    p = _norm(pat, target is crn_n)
    hit = p in target
    print(("PASS " if hit else "FAIL ") + name)
    if not hit:
        fail += 1

# programmatic T7 rows: values like 'country 0.24 0.12 fav_food' with row
# order preserved between 'task' and 'key finding 3'
t7s = crn_n.find("were faithfully translating")
t7e = crn_n.find("key finding 3", t7s)
zone = crn_n[t7s:t7e]
print("\nT7 zone head:", repr(zone[:700]))
for pair in [["country", "0.24", "0.12"], ["fav_food", "0.38", "0.45"],
             ["fav_drink", "0.34", "0.28"], ["fav_music_gen", "0.42", "0.23"],
             ["fav_sport", "0.35", "0.26"], ["fav_game", "0.50", "0.28"]]:
    # each pair token must appear in zone in this order
    pos = 0
    okrow = True
    for tok in pair:
        p = zone.find(tok, pos)
        if p < 0:
            okrow = False
            break
        pos = p + len(tok)
    print(("PASS " if okrow else "FAIL ") + "T7 row %s" % pair[0])
    if not okrow:
        fail += 1

print("\nFAIL count:", fail)
sys.exit(1 if fail else 0)