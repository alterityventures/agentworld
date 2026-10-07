#!/usr/bin/env python3
"""READ-ONLY: try PyPDF2 extraction of the Harman galley PDF; compare
quality against the on-disk clean txt. Writes harman-pypdf2.txt if usable."""
import os
here = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(here, "harman-vicarious-causation.pdf")
try:
    import PyPDF2
    r = PyPDF2.PdfReader(pdf)
    print("PyPDF2 pages:", len(r.pages))
    parts = []
    for i, pg in enumerate(r.pages):
        t = pg.extract_text() or ""
        parts.append("\n===GALLEY-PAGE %d===\n%s" % (i + 1, t))
    full = "\n".join(parts)
    out = os.path.join(here, "harman-pypdf2.txt")
    open(out, "w", encoding="utf-8").write(full)
    print("wrote", out, len(full), "chars")
    # quick probes on flattened text
    flat = "".join(ch.lower() for ch in full if not ch.isspace())
    for term in ["fourfold", "quadruple", "eidos", "quiddity", "realqualities",
                 "sensualqualities", "aether", "allure", "carpet"]:
        print(f"{term!r}: {full and flat.count(term)} hits")
    # last page contents
    print("--- last page head ---")
    print(parts[-1][:800])
except ImportError as e:
    print("PyPDF2 unavailable here:", e)