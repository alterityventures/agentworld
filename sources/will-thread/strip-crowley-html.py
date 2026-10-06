#!/usr/bin/env python3
"""strip-crowley-html.py — clean text of Liber AL from OTO-USGL HTML (t_15731c8f)."""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(HERE, "primary", "liber-al-oto-usa-print.html")
dst = os.path.join(HERE, "primary", "crowley-liber-al-oto-usa.txt")

raw = open(src, encoding="utf-8", errors="replace").read()
text = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
text = re.sub(r"<[^>]+>", " ", text)
text = html.unescape(text)
text = re.sub(r"\s+", " ", text)
open(dst, "w", encoding="utf-8").write(text)
print(f"chars={len(text)}")