#!/usr/bin/env python3
"""P-C vernacular audit, step 2: pull the Friston-2022 paper's THERMODYNAMIC
section (where entropy production / dissipation is discussed) from the text
layer, and the same passages from particular-physics. Target: how the FEP
relates 'free energy' to statistical-physics entropy production.

Uses read-style extraction via zlib streams + the PDF text operators,
falling back to substring context scans.
"""
import re
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pdf_blobs(path):
    raw = path.read_bytes()
    out = []
    for m in re.finditer(rb"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        if end == -1:
            continue
        try:
            out.append(zlib.decompress(raw[start:end]))
        except Exception:
            pass
    return out


def text_of(path):
    blobs = pdf_blobs(path)
    parts = []
    for b in blobs:
        for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)", b):
            s = m.group(0)[1:-1]
            s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
            if len(s) >= 2 and all(32 <= ch < 127 or ch in (9, 10, 13) for ch in s):
                parts.append(s.decode("latin-1"))
    return re.sub(r"\s+", " ", " ".join(parts))


for name in ["friston-fep-simpler-2201.06387.pdf",
             "friston-particular-physics-1906.10184.pdf"]:
    txt = text_of(HERE / name)
    low = txt.lower()
    print(f"== {name}: corpus {len(txt)}")
    for probe in ["dissipat", "entropy production", "landauer", "solenoid",
                  "thermodynamic", "self-evidencing", "model evidence",
                  "variational free energy", "shannon"]:
        idxs = [m.start() for m in re.finditer(probe, low)]
        print(f"  '{probe}': {len(idxs)}")
        for i in idxs[:3]:
            print(f"    CTX: ...{txt[max(0,i-130):i+len(probe)+130]}...")
    print()