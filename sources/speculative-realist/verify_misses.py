#!/usr/bin/env python3
"""Brute-force diagnostic: extract the raw byte sequence around the
anchors and print type-safe repr so the check can be constructed
programmatically (no hand-escaping)."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()
sqb = re.sub(r'\s+', '', bq)

i = sqb.find('wakingdream')
seg = sqb[i-60:i+20]
target = 'humanreasonisrevealedtohavebeenaninsect'
# does target appear immediately before with some chars?
print('target prefix found at end of seg?', seg.startswith(target[-40:]))
# find target then look at what follows
k = sqb.find(target)
print('target at', k, 'wakingdream at', i, 'gap:', repr(sqb[k+len(target):i]))
# the gap is the escape; so the verified quote is target+gap+'wakingdream'
verified = sqb[k:i+len('wakingdream')]
print('VERIFIED B8 SQUOZEN:', repr(verified))

j = sqb.find('claimofnihilisminitsmost')
m = sqb.find('acceptation', j)
verified_b1 = sqb[j:m+len('acceptation')+30]
print('VERIFIED B1 SQUOZEN:', repr(verified_b1[:140]))