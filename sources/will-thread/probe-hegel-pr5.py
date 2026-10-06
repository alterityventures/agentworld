#!/usr/bin/env python3
"""probe-hegel-pr5.py — PR §5-§7 verbatim + §27 (the will that wills itself) (t_15731c8f)."""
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

for marker in ["§ 5 [a]", "§ 6 [b]", "§ 7 [c]"]:
    idx = low.find(marker.lower())
    if idx >= 0:
        print("-----", marker, "-----")
        print(text[idx:idx + 2200])
        print()

i27 = low.find("free will which wills the free will")
if i27 >= 0:
    print("----- § 27 region -----")
    print(text[max(0, i27 - 2000):i27 + 400])