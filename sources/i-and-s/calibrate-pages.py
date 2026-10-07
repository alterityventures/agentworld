#!/usr/bin/env python3
"""Calibrate the is-full.txt PDF-page offsets against the book's PRINTED
page stamps (the extract carries printed numbers as bare lines). Cites
in 12-geist.md are PDF-relative; this prints the PDF->print offset map
for the cited loci so the mapping file can carry certified equivalents."""

with open("/Users/curtisfox/agentworld/sources/i-and-s/is-full.txt",
          errors="ignore") as f:
    t = f.read()

pages = t.split("<<<PAGE ")
import re

for pdfn in [13, 14, 15, 25, 118, 270, 271, 272, 273, 284, 341, 353, 384]:
    for p in pages:
        if p.startswith("%d>>>" % pdfn):
            body = [l.strip() for l in p.split(">>>", 1)[1].split("\n")
                    if l.strip()]
            # printed stamps are short numeric lines
            stamps = [l for l in body if re.fullmatch(r"\d{1,3}", l)]
            print("PDF %3d  stamps=%s  tail=%s  head=%s"
                  % (pdfn, stamps[:4], body[-2:], body[:2]))