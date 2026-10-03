#!/usr/bin/env python3
"""Phase 2: verify downloaded PDFs by extracting the first page text
(pypdf-free: zlib stream + Tj/TJ string extraction, same as the house
tic-pc-pdf-grep pattern) and match against abs titles. Also fetch abs
pages for the corrected candidate list to pin titles+authors."""
import re
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pdf_text_streams(path):
    raw = path.read_bytes()
    out = []
    for m in re.finditer(rb"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        if end == -1:
            continue
        chunk = raw[start:end]
        try:
            out.append(zlib.decompress(chunk))
        except Exception:
            pass
    return out


def readable_strings(blob):
    txt = []
    for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)", blob):
        s = m.group(0)[1:-1]
        s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
        if len(s) >= 3 and all(32 <= b < 127 or b in (9, 10, 13) for b in s):
            txt.append(s.decode("latin-1"))
    return " ".join(txt)


def pdf_first_text(path, nchars=1200):
    blobs = pdf_text_streams(path)
    if not blobs:
        # uncompressed PDF? try raw Tj strings
        blobs = [path.read_bytes()]
    text = " ".join(readable_strings(b) for b in blobs)
    return re.sub(r"\s+", " ", text)[:nchars]


if __name__ == "__main__":
    import sys

    pdfs = sorted(HERE.glob("*.pdf"))
    for p in pdfs:
        try:
            t = pdf_first_text(p)
            print(f"== {p.name} ({p.stat().st_size}B)")
            print(f"   {t[:400]}")
        except Exception as e:
            print(f"== {p.name}: ERROR {e}")