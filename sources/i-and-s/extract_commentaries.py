# Extract the Norris Pli essay + Vincent Le review text from their PDFs.
import PyPDF2 as p

def dump(src, dst, soft=True):
    r = p.PdfReader(src)
    parts = []
    for i, pg in enumerate(r.pages):
        try:
            t = pg.extract_text() or ""
        except Exception as e:
            t = f"[EXTRACT-ERROR {type(e).__name__}]"
        if soft:
            t = t.replace("\u00ad", "")
        parts.append(f"<<<PDFPAGE {i+1}>>>\n{t}")
    out = "\n".join(parts)
    open(dst, "w").write(out)
    print(dst, len(r.pages), "pages", len(out), "chars")

dump("pli-norris-kanzi.pdf", "pli-norris-kanzi.txt")
dump("cosmoshistory-vincentle.pdf", "cosmoshistory-vincentle.txt")