"""fetch-wo-07334.py — cron run 66: fetch Weight Oracles 2610.07334 at VERSION READ.
Route 1: PDF v1 (arxiv.org/pdf/2610.07334v1). Route 2: LaTeXML render (arxiv.org/html/2610.07334v1).
Version-read discipline: record byte size + PDF header + any version stamps.
"""
import urllib.request, sys, io

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
HDRS = {'User-Agent': 'research-fetch/0.1 (agentworld campaign; contact via repo)'}

def fetch(url, out, mode='wb'):
    req = urllib.request.Request(url, headers=HDRS)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if mode == 'wb':
        with open(out, 'wb') as f:
            f.write(data)
    else:
        with open(out, 'w', encoding='utf-8') as f:
            f.write(data.decode('utf-8', errors='replace'))
    return len(data)

# 1. PDF
n_pdf = fetch('https://arxiv.org/pdf/2610.07334v1', D + '2610.07334-v1.pdf')
head = open(D + '2610.07334-v1.pdf', 'rb').read(8)
print(f'PDF: {n_pdf} bytes, header={head!r}')

# 2. HTML render
req = urllib.request.Request('https://arxiv.org/html/2610.07334v1', headers=HDRS)
with urllib.request.urlopen(req, timeout=60) as r:
    status = r.status
    html = r.read().decode('utf-8', errors='replace')
with open(D + 'wo-07334-html.html', 'w', encoding='utf-8') as f:
    f.write(html)
print(f'HTML render: {status} {len(html)} bytes')
print('stamp check: has 2610.07334v1?', html.count('2610.07334v1'))
print('arxiv watermark:', 'arXiv:2610.07334' in html)
print('ERROR page?', 'No HTML for' in html[:2000] or 'not found' in html[:2000].lower())