#!/usr/bin/env python3
"""Final cleanup: convert the octal escapes (\\221 \\222 \\226 etc) to their
characters, fix ligature splits (e.g. 'alr eady'), and produce the clean
reading text brassier-nihil-unbound-clean.txt. Then print the key passages."""
import re

blob = open('brassier-nihil-unbound.txt').read()

# octal escapes \221 (') \222 (') \223 (") \224 (") \226 (–) \227 (—) \215 (…) etc.
def octal_sub(m):
    try:
        return chr(int(m.group(1), 8))
    except Exception:
        return m.group(0)

blob = re.sub(r'\\(\d{3})', octal_sub, blob)

# common split artifacts from kerning normalization
for a, b in [('alr eady', 'already'), ('e\\ ect', 'effect'), ('reser ve', 'reserve')]:
    blob = blob.replace(a, b)
blob = re.sub(r'(\w)\\ (\w)', r'\1\2', blob)

open('brassier-nihil-unbound-clean.txt', 'w').write(blob)
print('clean chars:', len(blob))

def show(phrase, before=260, after=420, maxn=3):
    print(f"\n######## {phrase!r} ########")
    n = 0
    for m in re.finditer(re.escape(phrase), blob):
        if n >= maxn:
            break
        s = max(0, m.start() - before)
        e = min(len(blob), m.end() + after)
        print('...' + blob[s:e] + '...')
        print('---')
        n += 1

show('organon of extinction')
show('everything is dead already', maxn=4)
show('will to know', maxn=2)
show('The disenchantment of the world', maxn=1)
show('meaning of being must be abandoned', maxn=1)