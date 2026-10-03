#!/usr/bin/env python3
"""Run-#17: extract the text layers of the two arm-2 PDFs whose read_file
extraction failed (Han-Chalmers 2605.30232: NeedsOcrError pages 32-33;
Beckmann-Butlin 2604.17031: no pages at all under read_file). Routes the
campaign's proven zlib-stream extractor (tic-pc-pdf-grep.py pattern) at the
FULL text run, writes .txt extractions alongside the PDFs.

Note: 2605.30232.pdf's `strings` check found the title words in the raw file,
so it carries a standard text layer — the read_file failure is one/both of
its two OCR-flagged pages breaking the extractor; a stream-extraction route
bypasses page parsing entirely.
"""
import re
import zlib
from pathlib import Path

S = Path.home() / "agentworld/sources/harness-probe/sweep-2026-10"
TARGETS = {
    "2605.30232": "han-chalmers-stream.txt",
    "2604.17031": "beckmann-butlin-stream.txt",
}
TITLE_WORDS = {
    "2605.30232": ["welfare", "punishment", "Recruits"],
    "2604.17031": ["Persona", "Individuation", "attention"],
}


def pdf_text_streams(path: Path) -> list:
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


def readable_strings(blob: bytes) -> list:
    txt = []
    for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)", blob):
        s = m.group(0)[1:-1]
        s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(b"\\\\", b"\\")
        if len(s) >= 2 and all(32 <= b < 127 or b in (9, 10, 13) for b in s):
            txt.append(s.decode("latin-1"))
    return txt


def main() -> None:
    for pid, outname in TARGETS.items():
        p = S / f"{pid}.pdf"
        blobs = pdf_text_streams(p)
        parts = []
        for b in blobs:
            parts.append(" ".join(readable_strings(b)))
        text = "\n".join(parts)
        text = re.sub(r"[ \t]+", " ", text)
        out = S / outname
        out.write_text(text, encoding="utf-8")
        low = text.lower()
        print(f"== {pid}: {len(blobs)} streams, {len(text)} chars -> {outname}")
        for w in TITLE_WORDS[pid]:
            # count in a joined form (stream boundaries can split words)
            print(f"   '{w}': joined_count={low.replace(chr(10),' ').count(w.lower())}")


if __name__ == "__main__":
    main()