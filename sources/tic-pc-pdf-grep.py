#!/usr/bin/env python3
"""P-C vernacular audit, step 1: grep the PDF text layers (pure-python,
zlib stream extraction, no external deps) for the audit's vocabulary.

Targets: 'negative entropy', 'negentropy', 'entropy' + face-adjacent words.
"""
import re
import zlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

PDFS = [
    "forster-dai-elbo-three-entropies-2010.14860.pdf",
    "vae-arxiv-1312.6114.pdf",
    "gaussian-vi-king-federici-2205.09190.pdf",
    "still-thermodynamics-of-prediction-1203.3271.pdf",
    "tishby-ib-dnn-1503.02406.pdf",
    "friston-fep-papers-2201.03436.pdf",
    "friston-fep-papers-2111.02419.pdf",
]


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
    """Extract ASCII runs (PDF text operators live as Tj/TJ strings)."""
    txt = []
    for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)", blob):
        s = m.group(0)[1:-1]
        s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
        if len(s) >= 2 and all(32 <= b < 127 or b in (9, 10, 13) for b in s):
            txt.append(s.decode("latin-1"))
    return txt


def main():
    targets = ["negative entropy", "negentropy", "Negentropy",
               "free energy", "surprisal", "compression"]
    for name in PDFS:
        p = HERE / name
        if not p.exists():
            print(f"== {name}: MISSING")
            continue
        blobs = pdf_text_streams(p)
        text = " ".join(" ".join(readable_strings(b)) for b in blobs)
        text = re.sub(r"\s+", " ", text)
        low = text.lower()
        print(f"== {name}: stream-decoded OK, corpus {len(text)} chars")
        for t in targets:
            n = low.count(t.lower())
            print(f"   '{t}': {n}")
        for t in ["negative entropy", "negentropy"]:
            # context windows
            hits = []
            for m in re.finditer(re.escape(t), low):
                a, b = max(0, m.start() - 110), min(len(text), m.end() + 110)
                hits.append(text[a:b])
                if len(hits) >= 3:
                    break
            for h in hits:
                print(f"   CTX: ...{h}...")


if __name__ == "__main__":
    main()