#!/opt/homebrew/bin/python3.14
"""parse-abs-2507.21509.py — extract title/dates/authors/abstract from the
freshly fetched arXiv abs API result for Chen 2507.21509 (Persona Vectors,
the P-B10 steering-machinery secondary). Abs-first discipline: this is the
pin source for the [UV] flag. Per-paper pin (correction-6 option 2 law):
writes pin-2507.21509.md; the shared arm2-abs-verified.txt stays untouched.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "abs-2507.21509.html").read_text()

entries = re.findall(r"<entry>(.*?)</entry>", raw, re.S)
if not entries:
    sys.exit("NO ENTRY — fetch failed or wrong page")
e = entries[0]

title = re.search(r"<title>(.*?)</title>", e, re.S)
published = re.search(r"<published>(.*?)</published>", e)
updated = re.search(r"<updated>(.*?)</updated>", e)
summary = re.search(r"<summary>(.*?)</summary>", e, re.S)
authors = re.findall(r"<name>(.*?)</name>", e)
ids = re.findall(r"<id>http://arxiv\.org/abs/([^<]+)</id>", e)

out = []
out.append("TITLE: " + (re.sub(r"\s+", " ", title.group(1)).strip() if title else "NONE"))
out.append("PUBLISHED: " + (published.group(1) if published else "?"))
out.append("UPDATED(API): " + (updated.group(1) if updated else "?"))
out.append("AUTHORS: " + ", ".join(authors[:8]) + (" et al." if len(authors) > 8 else ""))
out.append("API IDS SEEN: " + ", ".join(dict.fromkeys(ids)))
abs_txt = re.sub(r"\s+", " ", summary.group(1)).strip() if summary else ""
out.append("ABS: " + abs_txt)
print("\n".join(out))