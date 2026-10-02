"""Extract Haraway PDF text via read_file's extractor (pdftotext-like route).

Strategy: the built-in read_file extractor failed with NeedsOcrError on the
scanned PDF, so use macOS Vision OCR (proven in sources/negarestani/ per
HANDOFF: ocr_pdf.swift pattern) on the sympoiesis chapter pages only.
This script coordinates: it tells which pages contain 'Sympoiesis'.
"""
import re
import subprocess
import sys

SRC = "/Users/curtisfox/agentworld/sources/occult-feminist/haraway-staying-with-the-trouble.pdf"
OUT = "/Users/curtisfox/agentworld/sources/occult-feminist/haraway-sympoiesis-pages.txt"

# Page ranges to OCR (1-indexed book pages -> PDF page offsets estimated
# from the book's front matter; sympoiesis = book ch.3, pp. 58-98).
# The icamiami scan: ~313 PDF pages; front matter roughly 14 pages.
# We'll OCR a candidate window and grep for sympoiesis to locate precisely.
CANDIDATE_START = 60   # PDF page ~ 58 + ~8 front matter
CANDIDATE_END = 125    # book p.98 + margin


def main():
    # Check for the negarestani OCR script to reuse
    import os
    base = "/Users/curtisfox/agentworld/sources/negarestani/"
    for f in ["ocr_pdf.swift", "ocr_page.swift", "diag_ocr.py"]:
        print(f, os.path.exists(base + f))
    return 0


if __name__ == "__main__":
    sys.exit(main())