"""Full extraction of Intelligence and Spirit (592pp) via PyPDF2.
Per-page, newline-joined; page markers kept so section loci are citable
as 'p.NNN' matching the are.na/are-attached PDF pagination (which should
match the print edition since it is a straight scan/print-file).
"""
import PyPDF2 as p

SRC = "intelligence-and-spirit-full.pdf"
DST = "is-full.txt"

r = p.PdfReader(SRC)
n = len(r.pages)
parts = []
for i in range(n):
    try:
        t = r.pages[i].extract_text() or ""
    except Exception as e:
        t = f"[EXTRACT-ERROR {type(e).__name__}]"
    # normalize the soft-hyphen artefact PyPDF2 leaves as \xad at line-breaks
    t = t.replace("\u00ad", "")
    parts.append(f"<<<PAGE {i+1}>>>\n{t}")

out = "\n".join(parts)
with open(DST, "w", encoding="utf-8") as f:
    f.write(out)
print("pages:", n, "chars:", len(out))