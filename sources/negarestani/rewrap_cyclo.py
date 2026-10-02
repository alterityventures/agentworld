"""Rewrap the Cyclonopedia text-layer extraction into readable prose.
The extraction is one-word-per-line (TJ arrays per word). Reconstruct:
- merge single-word lines into paragraphs
- break at headings/section markers (words in CAPS or known section titles)
"""
import re

src = open("/Users/curtisfox/agentworld/sources/negarestani/cyclonopedia-extracted.txt").read()
lines = [l.strip() for l in src.split("\n")]
out = []
buf = []

KNOWN_HEADS = [
    "The Hohq of the Sipapu",  # placeholder; replaced below by page markers if any
]


def flush():
    if buf:
        out.append(" ".join(buf))
        buf.clear()


for l in lines:
    if not l:
        flush()
        continue
    # page-number-only lines
    if re.fullmatch(r"\d{1,3}", l):
        flush()
        out.append(f"\n[p.{l}]")
        continue
    # ALL-CAPS heading lines (>= 2 words or a distinctive word)
    if re.fullmatch(r"[A-Z0-9\-\u2014'&,\. ]{3,}", l) and len(l.split()) <= 8:
        flush()
        out.append("\n## " + l.title())
        continue
    buf.append(l)
flush()

text = "\n".join(out)
# collapse multiple blanks
text = re.sub(r"\n{3,}", "\n\n", text)
open("/Users/curtisfox/agentworld/sources/negarestani/cyclonopedia-readable.txt", "w").write(text)
print("wrote readable:", len(text), "chars")
print("paragraph count:", text.count("\n\n"))