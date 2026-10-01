"""Extract clean body text from the Superdark Factory chapter pages.

The site is a JS app but the prose is server-rendered inside the HTML;
stripping script/style/tags leaves the readable chapter. This script keeps
only the <main> content region when present, then normalizes whitespace.
"""
import html
import re
import sys
from pathlib import Path

for name in ["chapter-i-darkness", "chapter-ii-the-dark-stack",
             "chapter-iii-the-anything-factory"]:
    src = Path(__file__).parent / f"{name}.html"
    raw = src.read_text(encoding="utf-8", errors="ignore")
    # keep only the main/article region if present
    m = re.search(r"<(main|article)[^>]*>(.*?)</\1>", raw, re.S | re.I)
    body = m.group(2) if m else raw
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    # drop nav/footer landmarks
    body = re.sub(r"<(nav|footer|header)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body)
    text = html.unescape(text)
    # normalize: collapse whitespace but KEEP paragraph breaks (heuristic: 2+ spaces)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n\n", text)
    out = src.with_suffix(".txt")
    out.write_text(text.strip(), encoding="utf-8")
    print(f"{name}: {len(text)} chars -> {out.name}")