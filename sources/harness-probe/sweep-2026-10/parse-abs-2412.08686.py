"""Parse the fetched abs page for 2412.08686 (run #28)."""
import re, pathlib

raw = pathlib.Path("abs-2412.08686.html").read_text(errors="replace")
m = re.search(r'dateline">(.*?)</div>', raw, re.S)
print("DATELINE:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else "none")
m2 = re.search(r'citation_abstract" content="([^"]{0,500})', raw)
print("ABS-HEAD:", (m2.group(1)[:400] + "...") if m2 else "none")
# submission history block
h = re.search(r"submission-history(.*?)</div>", raw, re.S)
if h:
    hist = re.sub(r"<[^>]+>", " ", h.group(1))
    print("HISTORY:", re.sub(r"\s+", " ", hist).strip()[:400])