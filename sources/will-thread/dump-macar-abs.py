#!/opt/homebrew/bin/python3.14
"""Run 58: dump Macar v1 vs v5 abstract for the record (full text, both)."""
import re, html
P = '/Users/curtisfox/agentworld/sources/will-thread/'
for p in ['abs-2603.21396-v1.html', 'abs-2603.21396-v5.html']:
    h = open(P + p, encoding='utf-8', errors='replace').read()
    m = re.search(r'citation_abstract" content="([^"]+)"', h) or re.search(r'og:description" content="([^"]+)"', h)
    a = html.unescape(m.group(1)) if m else '?'
    print('='*20, p, '='*20)
    print(a)
    print()