#!/usr/bin/env python3
"""Test pypdf on a PDF with verbose diagnostics."""
import sys
import traceback

from pypdf import PdfReader

path = sys.argv[1]
try:
    r = PdfReader(path)
    print("pages:", len(r.pages))
    t = r.pages[0].extract_text()
    print("page0 text len:", len(t or ""))
    print(repr((t or "")[:300]))
except Exception:
    traceback.print_exc()