#!/opt/homebrew/bin/python3.14
"""Run 58: compare macar v1 vs v5 abstracts + count history rows."""
import re, html

P = '/Users/curtisfox/agentworld/sources/will-thread/'

def abstract_of(path):
    h = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'citation_abstract" content="([^"]+)"', h)
    if not m:
        m = re.search(r'og:description" content="([^"]+)"', h)
    return html.unescape(m.group(1)) if m else None

a1 = abstract_of(P + 'abs-2603.21396-v1.html')
a5 = abstract_of(P + 'abs-2603.21396-v5.html')
print('abstract identical v1==v5:', a1 == a5, '| len v1:', len(a1 or ''), 'len v5:', len(a5 or ''))
if a1 != a5:
    # find first divergence
    for i, (x, y) in enumerate(zip(a1 or '', a5 or '')):
        if x != y:
            print('first divergence at', i)
            print('v1:', (a1 or '')[max(0,i-60):i+120])
            print('v5:', (a5 or '')[max(0,i-60):i+120])
            break
# title
for p in ['abs-2603.21396-v1.html', 'abs-2603.21396-v5.html']:
    h = open(P + p, encoding='utf-8', errors='replace').read()
    m = re.search(r'citation_title" content="([^"]*)"', h)
    print(p, 'title:', m.group(1) if m else '?')

# count version rows in v5 page history
h5 = open(P + 'abs-2603.21396-v5.html', encoding='utf-8', errors='replace').read()
rows = re.findall(r'\[v(\d)\]', h5)
print('v5 history rows found:', rows)