#!/usr/bin/env python3
"""read-fg-post-r129.py — strip the fg/index.html to text (the run's
render) + head it; the census instruments run next on persisted bytes."""
import html
import re

P = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
     "fg-index-r129.html")
raw = open(P, encoding="utf-8").read()
# block-level breaks then strip
txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
txt = re.sub(r"<(p|div|li|h[1-6]|tr|section)[^>]*>", "\n", txt)
txt = re.sub(r"<[^>]+>", "", txt)
txt = html.unescape(txt)
txt = re.sub(r"\n\s*\n+", "\n\n", txt)
out = P.replace("fg-index-r129.html", "fg-render-r129.md")
open(out, "w").write(txt)
print("render:", len(txt), "chars ->", out)
print(txt[:3000])