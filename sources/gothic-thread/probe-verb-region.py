# dump the verb-definition region of witness (wiktionary) with tags collapsed
# probe-verb-region.py
import re, html

t = open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-wiktionary.clean.txt',
         encoding='utf-8').read()
lines = t.split('\n')
# find ALL occurrences of the word "Verb" as a heading and print following 30 non-empty lines
for i, ln in enumerate(lines):
    if ln.strip() == 'Verb':
        nonempty = [l for l in lines[i:i+60] if l.strip()]
        print('--- Verb block at line', i + 1)
        print(' | '.join(x.strip() for x in nonempty[1:26]))