#!/usr/bin/env python3
"""Debug the 12 FAIL patterns from verify-goel-05092-claims.py.
Test alternate normalization variants (LaTeXML math markup in HTML
render lives in <math alt=...> attributes)."""
import re, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

raw = open("goel-05092-html.html", errors="ignore").read()

def norm(s):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).lower()

crn_tags = norm(html.unescape(re.sub(r"<[^>]+>", " ", raw)))
crn_nospace = norm(html.unescape(re.sub(r"<[^>]+>", "", raw)))

pats = [
  "Given a language model M , a finetuned version M^{\prime} , and a natural language question q about the differences",
  "we train a LoRA (Hu et al., 2021) adapter A_{M} such that",
  "single fixed question q at both train and test time",
  "Latent Interpretation Tuning (Lit) method",
  "rank-16 LoRA Dit-adapter on 4,660",
  "performance remains high on both OOD triggers",
  "NO SENTENCE SHOULD LOOK LIKE THE HEADLINE",
  "essentially no cross-behavior generalization",
  "applied to the base model M to answer interesting questions about itself",
  "applying a weight diff \delta to I yields",
  "training an interpreter model I that is able to describe weight diffs",
]
for pat in pats:
    p = norm(pat)
    in_tags = p in crn_tags
    in_nospace = p in crn_nospace
    print(("TAG " if in_tags else ("NOSP " if in_nospace else "MISS")), pat[:70])
    if not in_tags and not in_nospace:
        # find the closest region: take a distinctive substring
        frag = norm(pat.split(",")[0])[:40]
        idx = crn_tags.find(frag)
        print("   closest frags region: idx=%d" % idx)
        if idx >= 0:
            print("   ...", crn_tags[max(0, idx-80):idx+240])
        frag2 = norm(pat.split()[-3] + " " + pat.split()[-2] + " " + pat.split()[-1])
        idx2 = crn_tags.find(frag2)
        if idx2 >= 0:
            print("   tail-region ...", crn_tags[max(0, idx2-100):idx2+160])