"""Verify PDFs in sources/selection-principle: extract text, confirm identity."""
import zlib, re, sys, os

SRC = "/Users/curtisfox/agentworld/sources/selection-principle"

def extract_pdf_text(path, max_streams=200):
    """Decompress FlateDecode streams and pull text operators."""
    raw = open(path, "rb").read()
    streams = re.findall(rb"stream\r?\n(.*?)endstream", raw, re.S)
    out = []
    for s in streams[:max_streams]:
        try:
            d = zlib.decompress(s)
        except Exception:
            continue
        # pull text from Tj / TJ operators
        for m in re.findall(rb"\((.*?)\)\s*Tj", d):
            out.append(m.decode("latin-1", "replace"))
        for m in re.findall(rb"\[(.*?)\]\s*TJ", d):
            # TJ arrays: concat the string chunks
            chunks = re.findall(rb"\((.*?)\)", m)
            out.append("".join(c.decode("latin-1", "replace") for c in chunks))
    return " ".join(out)

for fname in os.listdir(SRC):
    if not fname.endswith(".pdf"):
        continue
    path = os.path.join(SRC, fname)
    text = extract_pdf_text(path)
    print(f"=== {fname} ===")
    print(f"  extracted text length: {len(text)}")
    low = text.lower()
    probes = {
        "nader": ["reconsolidation", "anisomycin", "amygdala", "labile"],
        "sebens": ["self-locating", "born rule", "epistemic separability", "branch"],
    }
    which = "nader" if "nader" in fname else "sebens"
    for p in probes[which]:
        print(f"  contains '{p}':", p in low)
    print("  first 300 chars:", text[:300].strip()[:300])
    print()