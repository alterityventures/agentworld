"""Check available PDF libraries and their text extraction quality."""
mods = {}
for name in ("fitz", "pypdf", "PyPDF2", "pdfminer", "pdfplumber"):
    try:
        __import__(name)
        mods[name] = "OK"
    except Exception as e:
        mods[name] = f"NO ({type(e).__name__})"
for k, v in mods.items():
    print(k, "=", v)