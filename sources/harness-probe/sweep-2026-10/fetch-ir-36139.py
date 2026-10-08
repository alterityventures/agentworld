"""fetch-ir-36139.py — cron run 66: fetch Insecure Reporters 2609.36139
at VERSION READ (PDF v-numbered route + LaTeXML render), per the run-65
queue. Records byte size + stamps + version.
"""
import urllib.request

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
HDRS = {'User-Agent': 'research-fetch/0.1 (agentworld campaign; contact via repo)'}

def fetch(url, out, mode='wb'):
    req = urllib.request.Request(url, headers=HDRS)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if mode == 'wb':
        open(out, 'wb').write(data)
    else:
        open(out, 'w', encoding='utf-8').write(data.decode('utf-8', errors='replace'))
    return len(data)

n_pdf = fetch('https://arxiv.org/pdf/2609.36139v1', D + '2609.36139-v1.pdf')
print('PDF:', n_pdf, 'bytes, header=', open(D + '2609.36139-v1.pdf', 'rb').read(8))

try:
    n_html = fetch('https://arxiv.org/html/2609.36139v1', D + 'ir-36139-html.html', 'w')
    hm = open(D + 'ir-36139-html.html', encoding='utf-8', errors='replace').read()
    print('HTML:', n_html, 'bytes; stamps v1:', hm.count('2609.36139v1'))
except Exception as e:
    print('HTML fetch failed:', e)