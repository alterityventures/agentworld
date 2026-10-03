"""Extract text from the SR-wing PDFs using PyMuPDF if available, else pdfminer fallback.

Usage: /opt/homebrew/bin/python3.14 extract-sr-pdfs.py
Writes <stem>-text.txt next to each PDF.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
PDFS = [
    "grant-ontogeny-ontology-tropos.pdf",
    "conant-ashby-1970.pdf",
]

def extract_with_pymupdf(pdf: Path) -> str:
    import fitz  # PyMuPDF
    doc = fitz.open(pdf)
    pages = [page.get_text() for page in doc]
    doc.close()
    return "\n".join(pages)

def extract_with_pdfminer(pdf: Path) -> str:
    from pdfminer.high_level import extract_text
    return extract_text(str(pdf))

def main() -> None:
    tool = None
    try:
        import fitz  # noqa: F401
        tool = "pymupdf"
    except ImportError:
        try:
            import pdfminer  # noqa: F401
            tool = "pdfminer"
        except ImportError:
            print("NO_PDF_LIBRARY: install pymupdf or pdfminer into /opt/homebrew python3.14")
            sys.exit(2)
    for name in PDFS:
        pdf = HERE / name
        if not pdf.exists():
            print(f"MISSING: {pdf}")
            continue
        try:
            if tool == "pymupdf":
                text = extract_with_pymupdf(pdf)
            else:
                text = extract_with_pdfminer(pdf)
        except Exception as exc:  # noqa: BLE001
            print(f"EXTRACT_FAIL {name}: {exc}")
            continue
        out = pdf.with_suffix("").name + "-text.txt"
        (HERE / out).write_text(text, encoding="utf-8")
        print(f"OK {name} -> {out} ({len(text)} chars)")

if __name__ == "__main__":
    main()