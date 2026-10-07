# PyPDF2 extraction probe — does it honour ToUnicode CMaps?
import PyPDF2 as p
r = p.PdfReader("intelligence-and-spirit-full.pdf")
print("pages:", len(r.pages))
for pg in (5, 12, 20, 30, 60):
    try:
        t = r.pages[pg].extract_text() or ""
        print(f"--- page idx {pg}: {len(t)} chars ---")
        print(t[:600].encode("unicode_escape").decode()[:900])
    except Exception as e:
        print("page", pg, "ERR", type(e).__name__, e)