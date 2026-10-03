"""Extract verbatim abstracts + datelines from the cached arXiv abs pages (sweep-2026-10).

Read-only parse for pin files (per-paper pins; never regenerates a shared ledger).
"""
import re
import html as html_mod
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))

for fid in ["2511.01836", "2511.00617"]:
    path = os.path.join(HERE, f"abs-{fid}.html")
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read()
    print(f"=== {fid} ===")
    # submission history block
    m = re.search(r"submission-history(.*?)</div>", raw, re.S)
    if m:
        hist = re.sub(r"<[^>]+>", " ", m.group(1))
        hist = " ".join(html_mod.unescape(hist).split())
        print("HISTORY:", hist[:400])
    # abstract
    m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>', raw, re.S)
    if m:
        txt = re.sub(r"<[^>]+>", "", m.group(1))
        txt = html_mod.unescape(txt).strip()
        print("ABSTRACT:", txt)
    else:
        print("ABSTRACT: NOT FOUND", file=sys.stderr)
    print()