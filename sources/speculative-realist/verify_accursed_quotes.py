#!/usr/bin/env python3
"""Verify the remaining Accursed Share quotes: the potlatch-virtue passage,
the Aztec solar sacrifice passages, and the 'dissipation only for the giver'
line — the reconciliation section's load-bearing quotes."""
import re

blob = open('bataille-accursed-share-djvu.txt').read()
flat = re.sub(r'\s+', ' ', blob)
joined = re.sub(r'-\s+', '-', flat)

def check(label, phrase):
    ok = phrase in joined
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    if not ok:
        i = joined.find(phrase[:25])
        print('   near:', joined[max(0,i-100):i+320] if i>=0 else '(no fragment)')

check('gift power from losing',
 'this action that is brought to bear on others is precisely what constitutes the gift\u2019s power, which one acquires from the fact of losing')
check('limitless with limit',
 'The exemplary virtue of the potlatch is given in this possibility for man to grasp what eludes him, to combine the limitless movements of the universe with the limit that belongs to him')
check('dissipation only for giver',
 'The gift does not mean anything from the standpoint of general economy; there is dissipation only for the giver')
check('ideal unrepayable',
 'the ideal would be that a potlatch could not be repaid')
check('Aztec heart offered to sun',
 'tore out the heart, which he at once offered to the sun')

# pull the context of the Aztec solar sacrifice
i = joined.find('tore out the heart')
print('\n=== Aztec sacrifice context ===')
print(joined[max(0,i-500):i+300])