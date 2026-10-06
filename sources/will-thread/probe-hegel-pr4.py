#!/usr/bin/env python3
"""probe-hegel-pr4.py — find the PR §4-§11 opening verbatim (t_15731c8f)."""
import html
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")
raw = open(os.path.join(HERE, "hegel-pr-printrod.html"), encoding="utf-8", errors="replace").read()
text = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
text = re.sub(r"<[^>]+>", " ", text)
text = html.unescape(text)
text = re.sub(r"\s+", " ", text)
low = text.lower()

idx = low.find("§ 4")
if idx >= 0:
    print(text[idx:idx + 5000])
else:
    print("§ 4 NOT FOUND — searching alternatives")
    i2 = low.find("the territory of right")
    print(text[max(0, i2 - 200):i2 + 4500] if i2 >= 0 else "also not found")