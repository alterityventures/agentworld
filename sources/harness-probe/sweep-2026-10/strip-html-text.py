#!/opt/homebrew/bin/python3.14
"""strip-html-text.py — turn an arXiv HTML render into readable plain text.
Keeps paragraph flow; drops scripts/styles/math annotation noise.
Usage: strip-html-text.py <in.html> <out.txt>
"""
import html
import re
import sys
from pathlib import Path

src, dst = sys.argv[1], sys.argv[2]
raw = Path(src).read_text(errors="ignore")

# drop scripts/styles/head
raw = re.sub(r"<(script|style|head)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
# arXiv HTML: alttext carries the math; keep alt-text inline
raw = re.sub(r'<math[^>]*alttext="([^"]*)"[^>]*>.*?</math>', r" \1 ", raw, flags=re.S | re.I)
# block boundaries
raw = re.sub(r"</(p|div|h[1-6]|li|tr|figcaption|section)>", "\n", raw, flags=re.I)
raw = re.sub(r"<(br|hr)\s*/?>", "\n", raw, flags=re.I)
# strip remaining tags
raw = re.sub(r"<[^>]+>", "", raw)
raw = html.unescape(raw)
# collapse whitespace within lines, keep blank-line paragraph breaks
lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in raw.split("\n")]
out = "\n".join(ln for ln in lines if ln)
Path(dst).write_text(out)
print(f"{dst}: {len(out)} chars")