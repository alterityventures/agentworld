#!/usr/bin/env python3
"""Final Bataille quote verification: the three 'MISS' results were
quote-character artifacts (the OCR uses '' not '). Re-verify with the
correct quote marks; all others already GREEN."""
import re

blob = open('bataille-visions-of-excess-djvu.txt').read()
flat = re.sub(r'\s+', ' ', blob)
joined = re.sub(r'-\s+', '-', flat)

def check(label, phrase):
    ok = phrase in joined
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    if not ok:
        i = joined.find(phrase[:25])
        print('   near:', joined[max(0,i-80):i+300] if i>=0 else '(no fragment)')

check('humanity remains a minor (exact)',
 'humanity has remained a minor; humanity recognizes the right to acquire, to conserve, and to consume rationally, but it excludes in principle nonproductive expen-diture.')
check('power to lose (exact, hyphen artifact noted)',
 'power is char-acterized as power to lose. It is only through loss that glory and honor are linked to wealth.')
check('Mauss ideal (exact with OCR quotes)',
 "\u2018\u2018The ideal,\u2019\u2019 indicates Mauss, \u2018\u2018would be to give a potlatch and not have it returned.\u2019\u2019")