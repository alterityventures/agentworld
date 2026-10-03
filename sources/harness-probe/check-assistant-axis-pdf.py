#!/usr/bin/env python3
"""Identify sources/assistant-axis-paper.pdf BEFORE any use (version-discipline law).

Extracts a text layer if present, prints first-page title/author/arXiv-stamp
evidence, and greps for arXiv IDs. Read-only probe."""
import re
import sys
import zlib
from pathlib import Path

PDF = Path(__file__).resolve().parent.parent / "assistant-axis-paper.pdf"
data = PDF.read_bytes()
print(f"bytes: {len(data)}")

# 1) Fast raw scan: arXiv stamps often survive as literals in metadata/XMP.
for pat in (rb"arxiv\.org/[a-z]+/([0-9]{4}\.[0-9]{4,5})(v\d+)?", rb"arXiv:([0-9]{4}\.[0-9]{4,5})(v\d+)?"):
    for m in re.finditer(pat, data):
        print("raw-stamp:", m.group(0).decode(errors="replace"))

# 2) Text-layer probe: inflate FlateDecode streams and grep for title-like text.
chunks = []
for m in re.finditer(rb"stream\r?\n", data):
    start = m.end()
    end = data.find(b"endstream", start)
    if end < 0:
        continue
    raw = data[start:end]
    try:
        chunks.append(zlib.decompress(raw))
    except Exception:
        pass
blob = b"\n".join(chunks)
print(f"inflated-stream bytes: {len(blob)}")

# Extract text-ish operators: (text) Tj
texts = re.findall(rb"\((?:\\.|[^()\\])*\)\s*Tj", blob)
joined = b" ".join(texts[:4000])
# PDF string escapes: minimal unescape
joined = joined.replace(b"\\(", b"(").replace(b"\\)", b")")
print("--- first text-run sample ---")
print(joined[:1500].decode("latin-1", errors="replace"))

# ID candidates anywhere in inflated text
ids = sorted(set(re.findall(rb"(2[0-9]{3}\.[0-9]{4,5})v?[0-9]?", blob)))
print("--- arXiv IDs seen in text layer ---")
for i in ids[:20]:
    print(i.decode())