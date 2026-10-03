#!/usr/bin/env python3
"""LAST PASS on the 4 stubborn anchors: the \\x91 escapes are NOT decoded
because they are double-backslash then x91 — my regex has optional
double backslash but python's re treats '\\\\\\\\?' differently than
needed. Fix: explicit replace of the literal 4-char sequence '\\x91' etc.
B8's 'insect' anchor hit a DIFFERENT insect (Badiou); search 'wakingdream'.
B2: the passage begins mid-word in this interleaved stream; the FULL
sentence 'The disenchantment...' begins elsewhere — search the sentence
start directly."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()

# decode literal 4-char sequences like \x91 (backslash x 9 1)
for code, ch in [((92,120,57,49), '\u2018'), ((92,120,57,50), '\u2019'),
                 ((92,120,57,51), '\u201c'), ((92,120,57,52), '\u201d'),
                 ((92,120,57,54), '\u2013'), ((92,120,57,55), '\u2014')]:
    lit = ''.join(chr(c) for c in code)
    bq = bq.replace(lit, ch)

# also \NNN octal and \\- artifacts
def unesc(text):
    def rep(m):
        try:
            return chr(int(m.group(1), 8))
        except Exception:
            return m.group(0)
    return re.sub(r'\\(\d{3})', rep, text)
bq = unesc(bq)
bq = re.sub(r'\\\\(\w)', r'\1', bq)

sqb = re.sub(r'\s+', '', bq)
sqb = sqb.replace('alrready', 'already')

def check(label, anchor):
    ok = anchor in sqb
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    return ok

r = []
r.append(check('B1', 'nihilisminitsmost\u2018naive\u2019acceptation:existenceisworthless'))
r.append(check('B2 full sentence', 'Thedisenchantmentoftheworlddeservestobecelebratedasanachievementofintellectualmaturity,notbewailedasadebilitatingimpoverishment'))
r.append(check('B8', 'humanreasonisrevealedtohavebeenaninsect\u2019swakingdream'))
r.append(check('B13 (two-part, p.239 break noted)', 'philosophyisneitheramediumofaffirmation'))
print(f"\nRECOVERED: {sum(1 for x in r if x)}/{len(r)}")

# B13 two-part check: the conclusion sentence is split by the page interleave.
# Verify both halves:
h1 = 'butrathertheorganonofextinction' in sqb
h2 = 'philosophyisneitheramediumofaffirmation' in sqb
print('B13 halves:', h1, h2)