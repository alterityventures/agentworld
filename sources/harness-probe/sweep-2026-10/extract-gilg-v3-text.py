#!/opt/homebrew/bin/python3.14
"""Extract readable text from the arXiv v3 HTML render of Gilg et al. 2605.13339.

Route: arXiv HTML (LaTeXML) -> strip tags -> clean text. Same purpose as
han-chalmers-clean.txt's route (run #17). Output: gilg-v3-clean.txt.
"""
import html
import re

SRC = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/gilg-v3-html.html"
DST = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/gilg-v3-clean.txt"

raw = open(SRC, encoding="utf-8", errors="replace").read()

# Drop script/style blocks and comments
raw = re.sub(r"(?s)<script.*?</script>", " ", raw)
raw = re.sub(r"(?s)<style.*?</style>", " ", raw)
raw = re.sub(r"<!--.*?-->", " ", raw)
# Block-level tags -> newlines to preserve paragraph structure
raw = re.sub(r"(?i)</(p|div|h[1-6]|li|tr|section|figcaption)>", "\n", raw)
raw = re.sub(r"(?i)<br\s*/?>", "\n", raw)
# Math alttext is the only readable form of equations: keep it
raw = re.sub(r'alttext="([^"]*)"', r" [MATH: \1] ", raw)
# Strip remaining tags
raw = re.sub(r"<[^>]+>", " ", raw)
raw = html.unescape(raw)
# Collapse whitespace
raw = re.sub(r"[ \t]+", " ", raw)
raw = re.sub(r"\n\s*\n+", "\n\n", raw)

text = raw.strip()
open(DST, "w", encoding="utf-8").write(text)
print(f"wrote {len(text)} chars to {DST}")
print("sanity counts: 'preference' =", text.lower().count("preference"),
      "| 'persona' =", text.lower().count("persona"),
      "| 'Gemma' =", text.count("Gemma"),
      "| 'Qwen' =", text.count("Qwen"))