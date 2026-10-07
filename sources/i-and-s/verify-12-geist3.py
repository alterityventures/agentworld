#!/usr/bin/env python3
"""Final quote-verification rerun with OCR-tolerant matching (allow
mid-word line breaks like 'fur\\nnished')."""
import re

base = "/Users/curtisfox/agentworld/"
with open(base + "sources/i-and-s/is-full.txt", errors="ignore") as f:
    book = f.read()
# tolerant view: remove ALL whitespace
book_nospace = re.sub(r"\s+", "", book)

quotes = [
    "This book argues, from a functionalist perspective, that mind is only what it does; and that what it does is first and foremost realized by the sociality of agents",
    "Only in virtue of the multilayered semantic structure of language does sociality become a normative space of recognitive-cognitive rational agents",
    "I am only conscious of myself as minded and minding because I am being recognized by another minded and minding I",
    "there are no cerebral particular Is without mind as a collective geist",
    "The will of the child is the formal principle of its autonomy. It is the will to go beyond itself and to recognize that which recognizes it",
    "The formal and abstract will is precisely this power to act on the recognition of an external world (of things and communicants) as a necessary requirement for preserving the self-certainty of the ego",
    "mind is endowed with a history rather than a mere nature or past",
    "once there is a history of history, there is the possibility of abolishing what is given in history",
    "Anything can be furnished with mind, be it a rock or a piece of ‘Swiss cheese’",
    "tracking or keeping the score of other practitioners’",
    "the order of signifying is irreducible to the order of picturing",
]
failed = 0
for q in quotes:
    qn = re.sub(r"\s+", "", q)
    hit = qn in book_nospace
    print("OK " if hit else "MISS", q[:70])
    failed += (not hit)
print("FAILED:", failed)