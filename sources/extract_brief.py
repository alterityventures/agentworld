#!/usr/bin/env python3
"""Extract §8 (Agent Phenomenology) mentions of glossary/GitHub from the AGENTWORLD brief."""
import re, sys

try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

r = PdfReader('AGENTWORLD-Brief.pdf')
text = '\n'.join((p.extract_text() or '') for p in r.pages)
open('brief-full.txt', 'w').write(text)
print('pages:', len(r.pages), 'chars:', len(text))

lines = text.split('\n')
hits = []
for i, ln in enumerate(lines):
    if re.search(r'glossary|github|lexicon|long form|longform|moltbook|openclaw', ln, re.I):
        hits.append(i)

shown = set()
for i in hits:
    rng = range(max(0, i - 4), min(len(lines), i + 5))
    if any(j in shown for j in rng):
        continue
    shown.update(rng)
    print(f'--- around L{i} ---')
    print('\n'.join(lines[j] for j in rng))
    print()