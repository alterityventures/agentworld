#!/usr/bin/env python3
"""Check available PDF libs, then re-extract Fisher with the best one."""
import sys

have = {}
for mod in ["pdfminer", "fitz"]:
    try:
        __import__(mod)
        have[mod] = True
    except ImportError:
        have[mod] = False
print("available:", have)

SRC = "/Users/curtisfox/agentworld/sources/hyperstition/fisher-capitalist-realism.pdf"

if have.get("fitz"):
    import fitz
    doc = fitz.open(SRC)
    txt = "\n".join(pg.get_text() for pg in doc)
elif have.get("pdfminer"):
    from pdfminer.high_level import extract_text
    txt = extract_text(SRC)
else:
    sys.exit("no alternative extractor available")

DST = "/Users/curtisfox/agentworld/sources/hyperstition/fisher-capitalist-realism-v2.txt"
with open(DST, "w") as f:
    f.write(txt)
print("wrote", DST, len(txt), "chars")
for probe in ["easier to imagine", "reflexive impotence", "hyperstition",
              "capitalist realism", "depressive"]:
    print(probe, "->", txt.lower().count(probe.lower()))