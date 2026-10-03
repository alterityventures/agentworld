#!/usr/bin/env python3
"""Pull 'bounded by extinction' + the 'thought is bounded' passage and the
'meaning is local' question: search 'local'."""
import re

bq = open('brassier-nihil-unbound-readable.txt').read()

def show(phrase, back, fwd, maxn=2):
    n = 0
    for m in re.finditer(re.escape(phrase), bq):
        i = m.start()
        print('===', phrase, '@', i, '===')
        print(bq[max(0, i - back):i + fwd])
        print('---')
        n += 1
        if n >= maxn:
            break

show('bounded by extinction', 300, 500)
show('bounded physical organisms', 200, 300)