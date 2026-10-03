"""Extract PDF text via macOS textutil (TextKit route), macOS 26 box.

textutil converts PDF -> txt using the system text engine when given
-convert txt. Falls back to a raw zlib-stream scrape for PDFs where
TextKit fails. Usage: /opt/homebrew/bin/python3.14 extract-sr-textutil.py
"""
import re
import subprocess
import zlib
from pathlib import Path

HERE = Path(__file__).parent
PDFS = [
    "grant-ontogeny-ontology-tropos.pdf",
    "conant-ashby-1970.pdf",
]

def textutil_pdf(pdf: Path, out_txt: Path) -> bool:
    r = subprocess.run(
        ["/usr/bin/textutil", "-convert", "txt", "-output", str(out_txt), str(pdf)],
        capture_output=True, text=True,
    )
    return r.returncode == 0 and out_txt.exists() and out_txt.stat().st_size > 200

def raw_stream_scrape(pdf: Path) -> str:
    """FlateDecode every stream and keep printable text — the fallback."""
    data = pdf.read_bytes()
    chunks = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.DOTALL):
        raw = m.group(1)
        try:
            dec = zlib.decompress(raw)
        except zlib.error:
            dec = raw
        # keep only streams that decode to text-ish content
        try:
            txt = dec.decode("utf-8", errors="ignore")
        except Exception:  # noqa: BLE001
            continue
        if "Tj" in txt or "TJ" in txt or "BT" in txt:
            chunks.append(txt)
    # extract the string literals from Tj/TJ operators
    pieces = []
    for chunk in chunks:
        for sm in re.finditer(r"\(((?:[^()\\]|\\.)*)\)\s*Tj", chunk):
            pieces.append(sm.group(1))
        for sm in re.finditer(r"\[((?:[^\]])*)\]\s*TJ", chunk):
            inner = sm.group(1)
            for pm in re.finditer(r"\(((?:[^()\\]|\\.)*)\)", inner):
                pieces.append(pm.group(1))
    out = []
    for p in pieces:
        p = p.replace("\\(", "(").replace("\\)", ")").replace("\\", "")
        out.append(p)
    return "\n".join(out)

def main() -> None:
    for name in PDFS:
        pdf = HERE / name
        if not pdf.exists():
            print(f"MISSING {name}")
            continue
        stem = pdf.with_suffix("").name
        out_txt = HERE / (stem + "-text.txt")
        if textutil_pdf(pdf, out_txt):
            size = out_txt.stat().st_size
            print(f"OK textutil {name} -> {out_txt.name} ({size} bytes)")
        else:
            txt = raw_stream_scrape(pdf)
            out_txt.write_text(txt, encoding="utf-8")
            print(f"OK raw-scrape {name} -> {out_txt.name} ({len(txt)} chars)")

if __name__ == "__main__":
    main()