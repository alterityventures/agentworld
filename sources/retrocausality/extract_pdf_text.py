#!/usr/bin/env python3
"""Quick text extraction from a PDF via zlib stream decompression (crude, no deps).
Usage: extract_pdf_text.py <pdf> [max_chars]
"""
import re
import sys
import zlib


def extract(path: str, max_chars: int = 200000) -> str:
    data = open(path, "rb").read()
    chunks = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
        s = m.group(1)
        try:
            chunks.append(zlib.decompress(s))
        except Exception:
            pass
    blob = b"\n".join(chunks).decode("latin-1", "ignore")
    # pull text out of Tj/TJ operators
    text_parts = re.findall(r"\((.*?)\)\s*Tj", blob)
    if not text_parts:
        text_parts = re.findall(r"\[(.*?)\]\s*TJ", blob)
        blob2 = " ".join(text_parts)
        text_parts = re.findall(r"\((.*?)\)", blob2)
    return " ".join(text_parts)[:max_chars]


if __name__ == "__main__":
    path = sys.argv[1]
    mc = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    out = extract(path, mc)
    print(out)