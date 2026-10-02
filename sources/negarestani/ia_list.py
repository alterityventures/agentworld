"""List PDF files in an archive.org item via its metadata API."""
import json
import sys
import urllib.request

item = sys.argv[1] if len(sys.argv) > 1 else "b4d68a6d-01fb-48f1-9f64-1fcdaaf1cdfd"
url = f"https://archive.org/metadata/{item}"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
d = json.load(urllib.request.urlopen(req, timeout=60))
for f in d.get("files", []):
    if f.get("name", "").lower().endswith(".pdf"):
        print("PDF:", f["name"], f.get("size"))
print("server:", d.get("server"), "dir:", d.get("dir"))
for f in d.get("files", []):
    n = f.get("name", "")
    if n.lower().endswith(("_djvu.txt", ".txt")) or "text" in n.lower():
        print("TXT:", n, f.get("size"))