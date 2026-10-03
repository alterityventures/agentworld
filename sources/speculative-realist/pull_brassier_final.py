#!/usr/bin/env python3
"""Locate 'nothing has ever meant anything' and 'meaning of being must be
abandoned' in the SQUOZEN text (the clean text has letter-space splits).
Print squozen context directly."""
import re

sq = open('brassier-squozen.txt').read()

def pull(anchor, before, after, label):
    i = sq.find(anchor)
    if i < 0:
        # try case-insensitive-ish
        print(f"[no anchor] {label}")
        return
    print(f"\n######## {label} ########")
    print(sq[max(0, i - before):i + after])

pull('nothinghasevermeantanything', 400, 400, 'nothing has ever meant anything')
pull('meaningofbeingmustbeabandoned', 300, 300, 'meaning of being must be abandoned')
pull('horror', 0, 0, 'horror list (first 4)')
n = 0
for m in re.finditer(r'horror', sq):
    i = m.start()
    print('\n--- horror @', i, ':', sq[max(0,i-200):i+250])
    n += 1
    if n >= 4:
        break