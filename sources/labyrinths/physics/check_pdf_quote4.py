#!/usr/bin/env python3
"""Extract the exact wording around flat-index 80026 in the PDF text."""
import re
import zlib

raw = open("sources/labyrinths/physics/1604.00354.pdf", "rb").read()
chunks = []
for m in re.finditer(rb"stream\r?\n(.*?)endstream", raw, re.S):
    try:
        chunks.append(zlib.decompress(m.group(1)))
    except zlib.error:
        pass
text = b" ".join(chunks).decode("latin-1", errors="ignore")
flat = re.sub(r"[^a-z]", "", text.lower())
i = flat.find("onedimensional")
# Walk the ORIGINAL text to find the window whose flat projection contains i:
# simple approach — find candidate raw positions by looking for '(one-' ops.
for m in re.finditer(r"\(one-\)", text):
    j = len(re.sub(r"[^a-z]", "", text[:m.start()].lower()))
    if abs(j - i) < 5:
        start = max(0, m.start() - 800)
        end = m.end() + 800
        window = text[start:end]
        # Reconstruct readable text from the TJ ops in the window
        words = re.findall(r"\((.*?)\)", window)
        line = "".join(words)
        line = line.replace("\\035", "fl").replace("\\050", "(").replace("\\051", ")")
        print("RECONSTRUCTED:", line[:600])
        break