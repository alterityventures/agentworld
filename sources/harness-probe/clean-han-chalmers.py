#!/usr/bin/env python3
"""Run-#17 helper: strip arXiv-HTML tags for the Han-Chalmers paper
(2605.30232) into a clean text file. The PDF's fonts are CID-encoded so the
zlib stream route produced garbage; arXiv's own HTML render is the way in.
"""
import html
import re
from pathlib import Path

S = Path.home() / "agentworld/sources/harness-probe/sweep-2026-10"
RAW = S / "han-chalmers-html.html"
OUT = S / "han-chalmers-clean.txt"

t = RAW.read_text(encoding="utf-8")
t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
t = re.sub(r"<[^>]+>", " ", t)
t = html.unescape(t)
t = re.sub(r"[ \t]+", " ", t)
t = re.sub(r"\n\s*\n+", "\n\n", t)
OUT.write_text(t, encoding="utf-8")
print(len(t), "chars ->", OUT)