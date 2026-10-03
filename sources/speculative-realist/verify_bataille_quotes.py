#!/usr/bin/env python3
"""Verify the Bataille quotes against the on-disk djvu text (Notion of
Expenditure, Visions of Excess pp.116-129) + locate the solar-energy
passages in the introduction for the potlatch-with-the-sun framing."""
import re

blob = open('bataille-visions-of-excess-djvu.txt').read()
norm = re.sub(r'\s+', ' ', blob)
# the scan OCR uses '' style quotes; normalize them out for matching
flat = norm.replace("’’", '"').replace("‘‘", '"').replace("''", '"').replace("‘", "'").replace("’", "'")

def check(label, phrase):
    ok = phrase in flat
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    if not ok:
        i = flat.find(phrase[:30])
        print('   near:', flat[max(0,i-100):i+280] if i>=0 else '(no fragment)')

check('unproductive expenditures list',
 'luxury, mourning, war, cults, the construction of sumptuary monuments, games, spectacles, arts, perverse sexual activity')
check('loss as great as possible',
 'the accent is placed on a loss that must be as great as possible in order for that activity to take on its true meaning')
check('principle of loss',
 'This principle of loss, in other words, of unconditional expenditure')
check('humanity remains a minor',
 'conscious humanity has remained a minor; humanity recognizes the right to acquire, to conserve, and to consume rationally, but it excludes in principle nonproductive expenditure')
check('limitless loss',
 'at the mercy of a need for limitless loss, which exists endemically in a social group')
check('power to lose',
 'it is entirely directed toward loss in the sense that this power is characterized as power to lose')
check('glory through loss',
 'It is only through loss that glory and honor are linked to wealth')
check('ideal to give not returned',
 "The ideal, indicates Mauss, would be to give a potlatch and not have it returned")
check('gift as partial destruction',
 'The gift must be considered as a loss and thus as a partial destruction')
check('sublime/limit of horror',
 'it seems able to subsist only at the limits of horror')