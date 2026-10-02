#!/usr/bin/env python3
"""P-C audit, step 3: full context windows for the FEP self-audit passage
(the 'disingenuous' passage on second-law readings) from 2201.06387."""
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


txt = text_of(HERE / "friston-fep-simpler-2201.06387.pdf")
low = txt.lower()
i = low.find("disingenuous")
print("FULL PASSAGE around 'disingenuous':")
print(txt[max(0, i - 700):i + 1500])
print("\nSecond context: 'Landauer' passage, wide window:")
j = low.find("landauer")
print(txt[max(0, j - 600):j + 900])