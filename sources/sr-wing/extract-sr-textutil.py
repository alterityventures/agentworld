"""Extract PDF text via macOS textutil (TextKit route), macOS 26 box.

textutil converts PDF -> txt using the system text engine. If the output
still starts with the %PDF magic the conversion failed and we fall back
to a raw zlib-stream scrape. Usage: /opt/homebrew/bin/python3.14 extract-sr-textutil.py
"""
import re
import zlib
import subprocess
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
    if r.returncode != 0 or not out_txt.exists():
        return False
    head = out_txt.read_bytes()[:8]
    if head.startswith(b"%PDF") or out_txt.stat().st_size < 200:
        return False
    return True

def raw_stream_scrape(pdf: Path) -> str:
    """FlateDecode every stream and keep text-operator string literals."""
    data = pdf.read_bytes()
    pieces = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.DOTALL):
        raw = m.group(1)
        try:
            dec = zlib.decompress(raw)
        except zlib.error:
            continue
        txt = dec.decode("latin-1", errors="ignore")
        if "Tj" not in txt and "TJ" not in txt:
            continue
        for sm in re.finditer(r"\(((?:[^()\\]|\\.)*)\)\s*Tj", txt):
            pieces.append(sm.group(1))
        for sm in re.finditer(r"\[((?:[^\]])*)\]\s*TJ", txt):
            for pm in re.finditer(r"\(((?:[^()\\]|\\.)*)\)", sm.group(1)):
                pieces.append(pm.group(1))
    return "\n".join(
        p.replace("\\(", "(").replace("\\)", ")").replace("\\", "") for p in pieces
    )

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