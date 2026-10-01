#!/usr/bin/env python3
"""Extract headings from PROSE-long.html (Wayback page uses markdown-body article)."""
import os
import re
import html as htmllib

BASE = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(BASE, 'wayback-lexicon/PROSE-long.html'), encoding='utf-8', errors='replace').read()

# Find the markdown-body article
m = re.search(r'<article[^>]*class="[^"]*markdown-body[^"]*"[^>]*>(.*?)</article>', raw, re.S)
if not m:
    print('no article found')
    raise SystemExit(1)
body = m.group(1)
print(f'article body: {len(body)} chars')

hs = []
for hm in re.finditer(r'<(h[1-4])[^>]*>(.*?)</\1>', body, re.S):
    level = int(hm.group(1)[1])
    text = re.sub(r'<[^>]+>', '', htmllib.unescape(hm.group(2))).strip()
    hs.append((level, text))

print(f'{len(hs)} headings')
h2 = [t for lvl, t in hs if lvl == 2]
h3 = [t for lvl, t in hs if lvl == 3]
print(f'h2: {len(h2)}, h3: {len(h3)}')
for t in h2:
    print(f'  h2: {t}')
print('--- first 30 h3 ---')
for t in h3[:30]:
    print(f'  h3: {t}')

# Save the full heading list
with open(os.path.join(BASE, 'wayback-lexicon/PROSE-headings.txt'), 'w') as f:
    for lvl, t in hs:
        f.write(f'h{lvl}\t{t}\n')
print('saved PROSE-headings.txt')