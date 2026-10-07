# Probe available PDF-text extraction routes on this machine.
import importlib, shutil, subprocess

for mod in ["fitz", "pypdf", "PyPDF2", "pdfminer", "pdfplumber"]:
    try:
        m = importlib.import_module(mod)
        print(f"{mod}: OK", getattr(m, "__version__", getattr(m, "__doc__", "") or "")[:60])
    except Exception as e:
        print(f"{mod}: no ({type(e).__name__})")
print("pdftotext on PATH:", shutil.which("pdftotext"))
for p in ["/opt/homebrew/bin/pdftotext", "/usr/local/bin/pdftotext"]:
    print(p, "->", "exists" if __import__("os").path.exists(p) else "missing")
try:
    r = subprocess.run(["pdftotext", "-v"], capture_output=True, text=True, timeout=20)
    print("pdftotext -v:", (r.stderr or r.stdout).strip()[:100])
except Exception as e:
    print("pdftotext run fail:", type(e).__name__, e)