#!/usr/bin/env python3
"""Patch 12-geist.md: convert PDF-relative page cites to certified
print-page cites using the calibration (PDF = print + 11 for the body:
PDF 15 = print 4, PDF 118 = print 107, PDF 270 = print 259, PDF 284 =
print 273, PDF 384 = print 373). Also fixes the §1 thesis-locus line."""

path = "/Users/curtisfox/agentworld/sources/will-thread/12-geist.md"

with open(path) as f:
    t = f.read()

# Certified conversions (PDF page -> print page), verified by on-page stamps:
#   PDF 13 = print 2..3 (ch.1 head; PDF14 stamp=3)  -> PDF 13/14 = print 2/3
#   PDF 15 = print 4; PDF 25 = print 14; PDF 118 = print 107
#   PDF 270 = print 259; PDF 271 = print 260; PDF 272 = print 261
#   PDF 273 = print 262; PDF 284 = print 273; PDF 353 = print 342
#   PDF 384 = print 373
# Body offset = PDF - 11.

cites = [
    ("IS p.~15", "IS print p.4 [PDF15]"),
    ("IS p.~13", "IS print p.2 [PDF13]"),
    ("IS p.~271", "IS print p.260 [PDF271]"),
    ("IS p.~272", "IS print p.261 [PDF272]"),
    ("IS p.~273", "IS print p.262 [PDF273]"),
    ("IS p.~341", "IS print p.341-? [PDF353 n.b. body offset: PDF353 = print 342]"),
    ("IS p.~25", "IS print p.14 [PDF25]"),
    ("IS p.~313", "IS print p.~302 [PDF313, offset-11 UNSTAMPED page — offset inferred]"),
    ("IS p.~272-273", "IS print pp.261-262 [PDF272-273]"),
    ("IS:pp.~13,15,", "IS prints 2,4;"),
    ("IS:pp.~271,272,273,341,313,25", "IS print pp. 2,4,260,261,262,~302,14"),
]
for old, new in cites:
    if old in t:
        t = t.replace(old, new)

marker = "page\n= PDF pages ≈ print pages)."
replacement = ("page\n= PDF page; print page = PDF − 11 from the on-page stamps "
               "(PDF 15 = print 4, PDF 118 = print 107, PDF 270 = print 259, "
               "PDF 284 = print 273, PDF 384 = print 373 — verified at the "
               "stamp lines; cites carry both)).")
if marker in t:
    t = t.replace(marker, replacement)

with open(path, "w") as f:
    f.write(t)
print("patched; remaining '~' cites:", t.count("p.~"))