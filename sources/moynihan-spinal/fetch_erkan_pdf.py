# Fetch the true OJS download-galley PDF for the Erkan review, then dump text of both review PDFs.
import urllib.request, os, subprocess, sys

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
outdir = os.path.dirname(os.path.abspath(__file__))

# 1. fetch erkan true PDF
url = "https://cosmosandhistory.org/index.php/journal/article/download/813/1339/3488"
req = urllib.request.Request(url, headers=UA)
with urllib.request.urlopen(req, timeout=60) as r:
    data = r.read()
path = os.path.join(outdir, "erkan-cosmosandhistory.pdf")
with open(path, "wb") as f:
    f.write(data)
print(f"erkan-cosmosandhistory.pdf: 200 {len(data)} bytes; magic={data[:4]!r}")

# 2. text-extract both PDFs
for name in ["erkan-cosmosandhistory", "woodard-pulse"]:
    pdf = os.path.join(outdir, name + ".pdf")
    txt = os.path.join(outdir, name + "-clean.txt")
    for tool, args in [
        ("pdftotext", [ "pdftotext", "-layout", pdf, txt ]),
        ("python", None),
    ]:
        if tool == "pdftotext":
            try:
                subprocess.run(args, check=True, capture_output=True, timeout=120)
                with open(txt, encoding="utf-8", errors="replace") as f:
                    out = f.read()
                print(f"{name}-clean.txt (pdftotext): {len(out)} chars")
                break
            except Exception as e:
                continue
    else:
        # fallback: simple pypdf loop
        try:
            from pypdf import PdfReader
            reader = PdfReader(pdf)
            out = "\n".join((p.extract_text() or "") for p in reader.pages)
            with open(txt, "w", encoding="utf-8") as f:
                f.write(out)
            print(f"{name}-clean.txt (pypdf): {len(out)} chars")
        except Exception as e:
            print(f"{name}: EXTRACT FAIL {type(e).__name__}: {e}")