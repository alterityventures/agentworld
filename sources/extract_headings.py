#!/usr/bin/env python3
"""Accurate term extraction from Wayback GitHub blob HTML using heading tags."""
import json
import re
import html as htmllib
import os

BASE = os.path.dirname(os.path.abspath(__file__))

def headings(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    # find the embedded JSON payload with richText (rendered markdown)
    m = re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.+?)</script>', raw, re.S)
    if not m:
        print(f'{path}: no embedded payload')
        return None
    payload = json.loads(m.group(1))
    rich = payload.get('payload', {}).get('blob', {}).get('richText', '')
    # unescape unicode escapes in the JSON string already done by json.loads
    # extract headings with levels
    out = []
    for hm in re.finditer(r'<(h[1-4])[^>]*>(.*?)</\1>', rich, re.S):
        level = int(hm.group(1)[1])
        text = re.sub(r'<[^>]+>', '', htmllib.unescape(hm.group(2))).strip()
        out.append((level, text))
    return out

short_h = headings(os.path.join(BASE, 'wayback-lexicon/LEXICON-short.html'))
long_h = headings(os.path.join(BASE, 'wayback-lexicon/PROSE-long.html'))
print(f'LEXICON-short.html: {len(short_h)} headings')
for lvl, t in short_h:
    print(f'  h{lvl}: {t}')
print()
print(f'PROSE-long.html: {len(long_h)} headings')
h3_long = [t for lvl, t in long_h if lvl == 3]
print(f'  h3 count: {len(h3_long)}')
for t in h3_long[:60]:
    print(f'  h3: {t}')