#!/usr/bin/env python3
"""Fix remaining page-cite roughness in 12-geist.md:
- PDF341 does not exist (the scorekeeping passage IS the PDF353 page,
  print 342); drop the bogus 'IS p.~341' frame.
- The ch.5 attribution: the will-passages (PDF272-273, print 261-262)
  sit inside ch.5 Objectivity and Thought — confirm from the extract:
  PDF pages 270-273 carry header OBJECTIVITY AND THOUGHT. OK.
Also add the PDF-page for the scorekeeping quote explicitly."""
path = "/Users/curtisfox/agentworld/sources/will-thread/12-geist.md"
with open(path) as f:
    t = f.read()

old = ('deontic scorekeeping (IS print p.341-? [PDF353 n.b. body offset: '
       'PDF353 = print 342]: linguistic discursive practices')
new = ('deontic scorekeeping (IS print p.342 [PDF353, stamp verified]: '
       'linguistic discursive practices')
assert old in t
t = t.replace(old, new)

old2 = "[PRIMARY] The will's dual condition (IS pp.~272–273, ch. 5"
new2 = "[PRIMARY] The will's dual condition (IS print pp.261–262 [PDF272–273], ch. 5"
assert old2 in t
t = t.replace(old2, new2)

old3 = "IS print p.~302 [PDF313, offset-11 UNSTAMPED page — offset inferred]"
new3 = "IS print p.~302 [PDF313, unstamped page; offset-11 inferred, flag]"
assert old3 in t
t = t.replace(old3, new3)

old4 = "IS:pp.~13,15,"
assert old4 not in t  # already replaced
old5 = "IS print pp. 2,4,260,261,262,~302,14"
new5 = "IS print pp. 2,4,260,261,262,342,~302,14 (stamps verified except ~302)"
assert old5 in t
t = t.replace(old5, new5)

with open(path, "w") as f:
    f.write(t)
print("cleaned")