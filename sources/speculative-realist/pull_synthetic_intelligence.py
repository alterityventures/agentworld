#!/usr/bin/env python3
"""Pull the synthetic-intelligence/thanatropic-mimicry passage from ch2
(Brassier on Adorno-Horkheimer) — a direct agentworld cross-link — plus
verify the 'insect's waking dream' phrasing."""
import re

sq = open('brassier-squozen.txt').read()
clean = open('brassier-nihil-unbound-clean.txt').read()
ratio = len(clean) / len(sq)

i = sq.find('insects waking dream')
if i < 0:
    i = sq.find('wakingdream')
print('anchor at', i)
ci = int(i * ratio)
print(clean[max(0, ci - 1400):ci + 900])