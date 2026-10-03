#!/usr/bin/env python3
"""B4c: the readable file has 'anyone\\ ' (double-backslash artifact before
the space). Final check with that artifact; then write the definitive
provenance ledger file."""
import re

bq = open('brassier-nihil-unbound-readable.txt').read()
sq = re.sub(r'\s+', '', bq).replace('alrready', 'already')

# find the exact form
i = sq.find('Natureisnotour')
print(repr(sq[i:i+80]))