# dump MORE of the verb block (senses 2-3: "to see... occur")
# probe-verb-region3.py
import re

t = open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-wiktionary.clean.txt',
         encoding='utf-8').read()
lines = t.split('\n')
i = 3200
nonempty = [l.strip() for l in lines[i:i+260] if l.strip()]
print(' | '.join(nonempty[70:170]))