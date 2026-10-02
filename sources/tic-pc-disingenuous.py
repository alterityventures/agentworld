#!/usr/bin/env python3
"""P-C audit, step 5: wide window on the FEP 'disingenuous' passage (offset
found via lowercase scan, window on the raw text)."""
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
    return re.sub(r"\\0([0-9]{2})", lambda m: chr(int(m.group(1), 8)),
                  re.sub(r"\s+", " ", " ".join(parts)))


txt = text_of(HERE / "friston-fep-simpler-2201.06387.pdf")
i = txt.lower().find("disingen")
print(txt[max(0, i - 400):i + 1600])