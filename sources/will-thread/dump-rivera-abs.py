#!/opt/homebrew/bin/python3.14
"""Run 58: Rivera v1 vs v3 abstract comparison (title already differs)."""
import re, html
P = '/Users/curtisfox/agentworld/sources/will-thread/'
for p in ['abs-2511.21399-v1.html', 'abs-2511.21399.html']:
    h = open(P + p, encoding='utf-8', errors='replace').read()
    m = re.search(r'citation_abstract" content="([^"]+)"', h) or re.search(r'og:description" content="([^"]+)"', h)
    t = re.search(r'citation_title" content="([^"]*)"', h)
    a = html.unescape(m.group(1)) if m else '?'
    print('='*16, p, '| title:', t.group(1) if t else '?')
    print(a[:1450])
    print()