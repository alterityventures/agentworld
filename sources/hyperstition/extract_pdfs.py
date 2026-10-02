#!/usr/bin/env python3
"""Extract text layers from the fetched hyperstition-thread PDFs."""
import os
import sys

d = os.path.join(os.path.dirname(os.path.abspath(__file__)))

try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        sys.exit("no pypdf/PyPDF2 available")

STEMS = [
    "land-meltdown-xenopraxis",
    "land-fanged-noumena",
    "ccru-writings-1997-2003",
    "fisher-capitalist-realism",
    "plant-zeros-and-ones",
]

for stem in STEMS:
    p = os.path.join(d, stem + ".pdf")
    if not os.path.exists(p):
        print("MISSING:", stem)
        continue
    r = PdfReader(p)
    txt = "\n".join((pg.extract_text() or "") for pg in r.pages)
    out = os.path.join(d, stem + ".txt")
    with open(out, "w") as f:
        f.write(txt)
    print(stem, "pages:", len(r.pages), "chars:", len(txt))