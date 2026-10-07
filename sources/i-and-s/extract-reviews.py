#!/usr/bin/env python3
"""Extract text from the two review PDFs (Vincent Le Cosmos+History; Norris Pli)
into .txt files for line-citable loci. Uses the same PDF-library route as
extract_full.py (the sibling's verified tool on this box)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

import PyPDF2

for src, dst in [("cosmoshistory-vincentle.pdf", "vincentle-spirit-in-the-crypt.txt"),
                 ("norris-education-of-kanzi.pdf", "norris-education-of-kanzi.txt")]:
    r = PyPDF2.PdfReader(src)
    parts = []
    for i, p in enumerate(r.pages):
        try:
            t = p.extract_text() or ""
        except Exception as e:
            t = "[extract-error: %s]" % e
        parts.append("<<<PAGE %d>>>\n%s" % (i + 1, t))
    out = "\n".join(parts)
    with open(dst, "w") as f:
        f.write(out)
    print("%s -> %s  pages=%d chars=%d" % (src, dst, len(r.pages), len(out)))