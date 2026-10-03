#!/usr/bin/env python3
"""Diagnose the last 4: print repr slices on the DECODED squozen text."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()
def unesc(text):
    def rep(m):
        body = m.group(1)
        try:
            if body.startswith('x'):
                return chr(int(body[1:], 16))
            return chr(int(body, 8))
        except Exception:
            return m.group(0)
    return re.sub(r'\\\\?(x[0-9a-fA-F]{2}|\d{3})', rep, text)
bqn = unesc(bq)
sqb = re.sub(r'\s+', '', bqn)

for label, anchor in [
    ('B1', 'nihilisminitsmost'),
    ('B8', 'insect'),
    ('B13', 'organon'),
    ('B2', 'deservestobecelebrated'),
]:
    i = sqb.find(anchor)
    print(f"\n### {label} @ {i}")
    print(repr(sqb[max(0,i-20):i+170]))