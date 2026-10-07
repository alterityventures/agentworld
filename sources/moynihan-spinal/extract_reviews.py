# Extract text from the two review PDFs using PyPDF2 (available on this machine).
import os
from PyPDF2 import PdfReader

outdir = os.path.dirname(os.path.abspath(__file__))
for name in ["erkan-cosmosandhistory", "woodard-pulse"]:
    pdf = os.path.join(outdir, name + ".pdf")
    txt = os.path.join(outdir, name + "-clean.txt")
    try:
        reader = PdfReader(pdf)
        out = "\n".join((p.extract_text() or "") for p in reader.pages)
        with open(txt, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"{name}-clean.txt: {len(out)} chars, {len(reader.pages)} pages")
    except Exception as e:
        print(f"{name}: EXTRACT FAIL {type(e).__name__}: {e}")