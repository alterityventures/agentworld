#!/opt/homebrew/bin/python3.14
"""probe-abs-meta.py — extract og:description + version history block from a saved arXiv abs page."""
import re, sys

path = sys.argv[1]
t = open(path, encoding='utf-8', errors='replace').read()
m = re.search(r'og:description" content="([^"]+)', t)
summary = m.group(1) if m else 'NO-DESC'
summary = summary.replace('&quot;', '"').replace('&#39;', chr(39)).replace('&amp;', '&')
print(summary[:1600])
print('---HISTORY---')
for v in re.findall(r'\[v[0-9]+\][^<]*', t):
    print(v[:110])
print('---TITLE---')
m2 = re.search(r'citation_title" content="([^"]+)', t)
print(m2.group(1) if m2 else 'NO-TITLE')