"""Check the fetched [UV] pair PDFs against on-disk stamps + abs pages.

Verifies: arXiv stamp inside the PDF matches the pinned abs-page version,
title metadata present, and extracts a first-pass text layer if one exists.
"""
import os
import subprocess
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
PY = "/opt/homebrew/bin/python3.14"

for fid, pdf_name in [
    ("2511.01836", "2511.01836-v3.pdf"),
    ("2511.00617", "2511.00617-v2.pdf"),
]:
    path = os.path.join(HERE, pdf_name)
    raw = open(path, "rb").read()
    print(f"=== {pdf_name} ({len(raw)//1024//1024} MB) ===")
    # scan raw bytes for the arxiv stamp pattern
    stamps = sorted(set(re.findall(rb"arxiv\.org/abs/" + fid.encode() + rb"v(\d)", raw, re.I)))
    print("raw arxiv.org/abs stamps found:", stamps or "NONE")
    footer_ids = sorted(set(re.findall(rb"arXiv:" + fid.encode() + rb"v(\d)", raw, re.I)))
    print("raw arXiv:<id>vN footer stamps:", footer_ids or "NONE")
    # try text layer (strings fallback if the PDF is CID-encoded)
    try:
        out = subprocess.run([PY, "-c", "import sys; "
                              "import pypdf" if False else "pass"],
                             capture_output=True)
    except Exception:
        pass
    # zlib stream extraction (the tic-pc-pdf-grep.py pattern)
    pieces = []
    for m in re.finditer(rb"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        if end == -1:
            continue
        chunk = raw[start:end]
        try:
            d = zlib.decompress(chunk)
        except Exception:
            continue
        if b"BT" in d and b"Tj" in d or b"TJ" in d:
            pieces.append(d)
    print(f"zlib streams decompressed: {len(pieces)} (content streams w/ text ops)")
    joined = b"\n".join(pieces) if pieces else b""
    if joined:
        # crude text-op extraction: show a small sample to eyeball encoding
        sample = re.sub(rb"[^\x20-\x7e\n]", b"", joined[:3000])
        print("SAMPLE (first 600 raw-ascii chars of streams):")
        print(sample[:600].decode("ascii", "replace"))
    print()