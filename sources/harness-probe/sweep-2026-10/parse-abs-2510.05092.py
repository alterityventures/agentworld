"""Parse abs-2510.05092 (Goel) — dateline + abstract (run #28)."""
import re, pathlib

raw = pathlib.Path("abs-2510.05092.html").read_text(errors="replace")
m = re.search(r'dateline">(.*?)</div>', raw, re.S)
print("DATELINE:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else "none")
m2 = re.search(r'citation_abstract" content="([^"]+)"\s*/?>', raw)
abs_txt = m2.group(1) if m2 else "none"
abs_txt = abs_txt.replace("&#39;", "'").replace("&quot;", '"')
print("ABS:", abs_txt[:1800])