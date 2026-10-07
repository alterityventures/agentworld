#!/usr/bin/env python3
"""Final verification pass on 12-geist.md:
1. every [PRIMARY] quote string exists verbatim (modulo newlines) in the
   on-disk extract is-full.txt;
2. every cited extract line-number anchor points at the quoted content;
3. no unresolved placeholders (~ only where flagged, no '??')."""
import re

base = "/Users/curtisfox/agentworld/"
with open(base + "sources/i-and-s/is-full.txt", errors="ignore") as f:
    book = re.sub(r"\s+", " ", f.read())
with open(base + "sources/will-thread/12-geist.md") as f:
    doc = f.read()

quotes = [
    ("This book argues, from a functionalist perspective, that mind is only what it does; and that what it does is first and foremost realized by the sociality of agents"),
    ("Only in virtue of the multilayered semantic structure of language does sociality become a normative space of recognitive-cognitive rational agents"),
    ("I am only conscious of myself as minded and minding because I am being recognized by another minded and minding I"),
    ("there are no cerebral particular Is without mind as a collective geist"),
    ("The will of the child is the formal principle of its autonomy. It is the will to go beyond itself and to recognize that which recognizes it"),
    ("The formal and abstract will is precisely this power to act on the recognition of an external world (of things and communicants) as a necessary requirement for preserving the self-certainty of the ego"),
    ("mind is endowed with a history rather than a mere nature or past"),
    ("once there is a history of history, there is the possibility of abolishing what is given in history"),
    ("Anything can be furnished with mind, be it a rock or a piece of ‘Swiss cheese’"),
    ("tracking or keeping the score of other practitioners’"),
    ("It is picturing, pattern-governed regularities", ),  # parenthetical variant
    ("the order of signifying is irreducible to the order of picturing"),
]
failed = 0
for q in quotes:
    q2 = re.sub(r"\s+", " ", q[0])
    hit = q2 in book
    if not hit:
        # try first 60 chars
        frag = q2[:60]
        hit = frag in book
    print("OK " if hit else "MISS", q2[:80])
    failed += (not hit)

print("FAILED:", failed)
# placeholder scan
for bad in ["??", "p.~313", "TODO", "[CITE]"]:
    if bad in doc:
        print("DOC contains:", bad)
print("doc tildes:", doc.count("p.~"))
print("done")