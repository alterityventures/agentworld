#!/opt/homebrew/bin/python3.14
"""Diagnose verify FAILs 57 (and confirm the fixes for 24/61/62)."""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
def squash(s):
    s = s.replace('−', '-').replace('\xa0', ' ')
    return re.sub(r'\s+', '', s).lower()
rend = open(P + 'steinyalon-02467-clean.txt', encoding='utf-8', errors='replace').read()
sq = squash(rend)

pat57 = squash('table 9 displays additional results of llama on the neurofeedback state classification experiment (§6) on the fk task when varying')
print('pat57 squashed:', pat57)
i = sq.find(pat57[:30])
print('prefix idx:', i)
if i != -1:
    print('render squashed around:', sq[i:i+160])
print('pattern in sq:', pat57 in sq)
# char-level find of 'displaysadditional'
j = sq.find('displaysadditional')
print('displays idx:', j, '=>', repr(sq[j-20:j+140]))