#!/usr/bin/env python3
"""Read-only identification probe for sources/lindsey-introspective-awareness-2601.01828.pdf.

Verifies BEFORE any use (version-discipline law, run-#18): raw arXiv stamps
+ first text-run sample + inflated arXiv IDs. NO writes (correction-6 law:
read-only probes must not touch shared pin/ledger files)."""
import re
import zlib
from pathlib import Path

PDF = Path(__file__).resolve().parent.parent / "lindsey-introspective-awareness-2601.01828.pdf"
data = PDF.read_bytes()
print(f"bytes: {len(data)}")

# 1) Raw scan for arXiv stamps surviving in metadata/XMP/metadata strings.
for pat in (rb"arxiv\.org/[a-z]+/([0-9]{4}\.[0-9]{4,5})(v\d+)?", rb"arXiv:([0-9]{4}\.[0-9]{4,5})(v\d+)?"):
    for m in re.finditer(pat, data):
        print("raw-stamp:", m.group(0).decode(errors="replace"))

# 2) Inflate FlateDecode streams, grep text operators.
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

texts = re.findall(rb"\((?:\\.|[^()\\])*\)\s*Tj", blob)
joined = b" ".join(texts[:6000])
joined = joined.replace(b"\\(", b"(").replace(b"\\)", b")")
print("--- first text-run sample ---")
print(joined[:1800].decode("latin-1", errors="replace"))

ids = sorted(set(re.findall(rb"([0-9]{4}\.[0-9]{4,5})(?:v[0-9]+)?", blob)))
print("--- arXiv IDs seen in inflated text layer ---")
for i in ids[:30]:
    print(i.decode())

# 3) Page-tree count (count of /Type /Page objects across all streams)
pages = blob.count(b"/Type /Page") + blob.count(b"/Type/Page")
print(f"page-object occurrences in inflated streams: {pages}")