#!/usr/bin/env python3
"""Pull the exact wording of the meaning-as-regional/bounded claim. From
the interview (rantswithintheundeadgod source): 'this capacity to
understand meaning as a regional or bounded phenomenon marks a fundamental
progress in cognition'. Check the book for 'regional'."""
import re

bq = open('brassier-nihil-unbound-readable.txt').read()
sq = re.sub(r'\s+', '', bq)

for m in re.finditer(r'regional', sq):
    i = m.start()
    print('regional @', i, ':', sq[max(0,i-120):i+160])
    print('---')