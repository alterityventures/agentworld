#!/usr/bin/env python3
"""The text layer has mid-word space artifacts ('alr eady', 'T r uth',
'he or sheis'). Normalize letter-space splits before quote verification:
collapse single spaces between letters that form words when joined.
Simpler: build a 'squozen' copy with ALL spaces removed for
substring checks, and a space-normalized copy for reading."""
import re

blob = open('brassier-nihil-unbound-clean.txt').read()

# fix known letter-space splits by squozen matching: for the quotes we need,
# check against the fully-squozen text.
squozen = re.sub(r'\s+', '', blob).replace('alrready', 'already')
open('brassier-squozen.txt', 'w').write(squozen)
print('squozen chars:', len(squozen))

def check(label, phrase):
    sq = re.sub(r'\s+', '', phrase)
    ok = sq in squozen
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    if not ok:
        frag = sq[:30]
        i = squozen.find(frag[:20])
        print('   near:', squozen[max(0,i-80):i+200] if i >= 0 else 'no fragment')

check('organon of extinction (full)',
  'philosophy is neither a medium of affirmation without correspondence nor a source of justification, but rather the organon of extinction')
check('nihilism naive acceptation',
  'nihilism in its most naive acceptation: existence is worthless')
check('disenchantment celebrated',
  'The disenchantment of the world deserves to be celebrated as an achievement of intellectual maturity, not bewailed as a debilitating impoverishment')
check('nihilism corollary of realism',
  'the unavoidable corollary of the realist conviction that there is a mind-independent reality')
check('indifferent oblivious',
  'indifferent to our existence and oblivious to the values and meanings which we would drape over it in order to make it more hospitable')
check('dead already',
  'everything is dead already')
check('binding of extinction (full)',
  'philosophy achieves a binding of extinction, through which the will to know is finally rendered commensurate with the in-itself')
check('thought vs living interests',
  'interests of living')
check('already happened (transcendental efficacy)',
  'already happened')
check('posthumous',
  'posthumous')