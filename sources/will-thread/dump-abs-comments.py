#!/opt/homebrew/bin/python3.14
"""Run 58: extract the abs Comments field (fence-relevant: venue tag) + authors, per page."""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
for p in ['abs-2603.21396-v5.html', 'abs-2511.21399-v1.html', 'abs-2602.20031.html']:
    h = open(P + p, encoding='utf-8', errors='replace').read()
    m = re.search(r'Comments:\s*</td>\s*<td[^>]*>(.*?)</td>', h, flags=re.S)
    if not m:
        m2 = re.search(r'>([^<>]{0,300})</td>', h[h.find('Comments:'):h.find('Comments:') + 900], flags=re.S) if 'Comments:' in h else None
        m = m2
    c = re.sub(r'<[^>]+>', ' ', m.group(1)).strip() if m else '(none)'
    c = re.sub(r'\s+', ' ', c)
    print(f'== {p}\n   comments: {c[:240]}')