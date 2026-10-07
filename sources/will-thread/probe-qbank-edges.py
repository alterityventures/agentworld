#!/opt/homebrew/bin/python3.14
"""Run 58: honesty checks on the q-scan edge cases (Q3 hits in Rivera; [d] anchor form)."""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + 'rivera-21399-clean.txt', encoding='utf-8', errors='replace').read().lower()
print('== Q3 contexts (training data / data mix) ==')
for m in re.finditer(r'training data|data mix|include[sd]? data about', t):
    print('  ...', t[max(0, m.start()-90):m.end()+60].replace('\n', ' '), '...')
print('== probing-awareness bullet (why [d] missed) ==')
i = t.find('probing awareness')
print(t[i-30:i+220] if i != -1 else 'NOT FOUND')
h = open(P + 'abs-2604.13051.html', encoding='utf-8', errors='replace').read()
m = re.search(r'citation_abstract" content="([^"]+)"', h) or re.search(r'og:description" content="([^"]+)"', h)
import html as H
print('== Chua 2604.13051 abstract (truncated 1500) ==')
print(H.unescape(m.group(1))[:1500] if m else '?')