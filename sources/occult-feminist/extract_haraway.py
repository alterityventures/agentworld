"""Extract text from the Haraway PDF into a wrapped txt for reading."""
import sys

try:
    import pypdf
    Reader = pypdf.PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader  # type: ignore
    except ImportError:
        PdfReader = None
        Reader = None

SRC = "/Users/curtisfox/agentworld/sources/occult-feminist/haraway-staying-with-the-trouble.pdf"
OUT = "/Users/curtisfox/agentworld/sources/occult-feminist/haraway-staying-with-the-trouble.txt"


def main():
    if Reader is None:
        print("NO_PDF_LIB")
        return 1
    reader = Reader(SRC)
    n = len(reader.pages)
    print(f"pages: {n}")
    chunks = []
    for i, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ""
        except Exception as e:  # noqa: BLE001
            text = ""
            print(f"page {i} extract error: {e}")
        chunks.append(text)
    full = "\n\f\n".join(chunks)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(full)
    print(f"wrote {len(full)} chars to {OUT}")
    # quick sanity: key terms present?
    low = full.lower()
    for term in ["sympoiesis", "carrier bag", "making-with", "autopoiesis"]:
        print(term, "->", low.count(term))
    return 0


if __name__ == "__main__":
    sys.exit(main())