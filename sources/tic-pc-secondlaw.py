#!/usr/bin/env python3
"""P-C audit, step 4: hunt the 'second law' / 'disingenuous' passage in the
FEP-simpler paper. The first hit was an artifact of extraction ordering
(cut into the title block). Regex over the full corpus for nearby words."""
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
print("occurrences of 'disingen':", [m.start() for m in re.finditer("disingen", low)])
print("occurrences of 'second la':", len(re.findall("second la", low)))
for m in re.finditer("second la", low):
    i = m.start()
    print("CTX:", txt[max(0, i - 250):i + 250].replace("\\", ""))
    print("---")