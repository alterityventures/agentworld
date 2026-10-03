#!/usr/bin/env python3
"""Verify the task-critical Brassier quotes verbatim against the on-disk
extract (fetch discipline: every quote in the adversary file must be
machine-checked against the primary before the file is committed)."""
import re

blob = open('brassier-nihil-unbound-clean.txt').read()
# normalize whitespace for matching
norm = re.sub(r'\s+', ' ', blob)

def check(label, phrase):
    ok = phrase in norm
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    if not ok:
        # find closest fragment
        frag = phrase[:40]
        idx = norm.find(frag)
        print('   near:', norm[max(0,idx-60):idx+260] if idx >= 0 else 'no fragment')
    return ok

results = []
results.append(check('organon of extinction',
    'philosophy is neither a medium of affirmation without correspondence nor a source of justification, but rather the organon of extinction'))
results.append(check('nihilism naive acceptation',
    'nihilism in its most \u2018naive\u2019 acceptation: existence is worthless'))
results.append(check('disenchantment celebrated',
    'The disenchantment of the world deserves to be celebrated as an achievement of intellectual maturity, not bewailed as a debilitating impoverishment'))
results.append(check('nihilism as corollary of realism',
    'the unavoidable corollary of the realist conviction that there is a mind-independent reality'))
results.append(check('indifferent to existence',
    'indifferent to our existence and oblivious to the \u2018values\u2019 and \u2018meanings\u2019 which we would drape over it in order to make it more hospitable'))
results.append(check('meaning regional/bounded',
    'to understand the meaninglessness of existence'))
results.append(check('binding of extinction',
    'philosophy achieves a binding of extinction, through which the will to know is finally rendered commensurate with the in-itself'))
results.append(check('thoughts interests vs living',
    'interests of living'))
results.append(check('dead already (Lyotard/Brassier)',
    'everything is dead already'))
results.append(check('wretched ape-ish?', 'wretched'))

# count occurrences of the phrases we will cite
for p in ['dead already', 'extinction is real', 'extinction has already happened',
          'transcendental', 'unbinding', 'meaningless', 'trauma']:
    print(f"count {p!r}: {norm.count(p)}")

print('GREEN count:', sum(1 for r in results if r), '/', len(results))