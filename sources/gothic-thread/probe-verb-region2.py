# full verb block dump (wiktionary witness, 2nd Verb heading)
# probe-verb-region2.py
import re

t = open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-wiktionary.clean.txt',
         encoding='utf-8').read()
lines = t.split('\n')
i = 3200
nonempty = [l.strip() for l in lines[i:i+130] if l.strip()]
print(' | '.join(nonempty[:70]))