#!/usr/bin/env python3
"""Extract text layers from the two [UV] pair PDFs fetched this run (run #21):
Ji-An 2505.13763v2 (LLMs Can Metacognitively Monitor+Control Activations) and
Binder 2410.13787v1 (Looking Inward). Output line-numbered text files for
full reads. Read-only on PDFs; writes only the derived .txt files."""
import zlib, re
from pathlib import Path

def extract_streams(pdf_path: Path, out_path: Path):
    try:
        import pypdf
        r = pypdf.PdfReader(str(pdf_path))
        with out_path.open("w", encoding="utf-8") as f:
            for i, page in enumerate(r.pages):
                try:
                    t = page.extract_text() or ""
                except Exception as e:
                    t = f"[PAGE {i+1} EXTRACT ERROR: {e}]"
                f.write(f"\n=== PAGE {i+1} ===\n")
                f.write(t)
        print(f"pypdf OK: {out_path} ({out_path.stat().st_size} bytes)")
        return True
    except ImportError:
        pass
    # zlib stream route
    data = pdf_path.read_bytes()
    texts = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
        raw = m.group(1)
        try:
            dec = zlib.decompress(raw.strip(b"\r\n"))
        except Exception:
            continue
        if b"Tj" in dec or b"TJ" in dec or b"BT" in dec:
            texts.append(dec.decode("latin-1", errors="replace"))
    with out_path.open("w", encoding="utf-8") as f:
        for i, t in enumerate(texts):
            f.write(f"\n=== STREAM {i} ===\n")
            f.write(t)
    print(f"zlib route: {len(texts)} text streams -> {out_path} ({out_path.stat().st_size} bytes)")

base = Path(__file__).resolve().parent
for pdf, out in [
    ("2505.13763-v2.pdf", "jian-13763-text.txt"),
    ("2410.13787-v1.pdf", "binder-13787-text.txt"),
]:
    p = base / pdf
    o = base / out
    if o.exists():
        print(f"skip {out}: exists")
        continue
    extract_streams(p, o)