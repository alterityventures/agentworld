#!/usr/bin/env python3
"""Print the decoded (escaped) bytes at B1/B2/B4/B8/B13 to see what remains."""
import re

bq = open('brassier-nihil-unbound-decoded.txt').read()
sq = re.sub(r'\s+', '', bq)

for label, anchor in [('B1', 'acceptation:existence'), ('B2', 'deservestobecelebrated'),
                      ('B4', 'obliviousto'), ('B8', 'wakingdream'),
                      ('B13', 'organonofextinction')]:
    i = sq.find(anchor)
    print(f"\n### {label} @ {i}")
    print(repr(sq[max(0, i-90):i+90]))