# locate the REAL "increase of happiness" passage if any exists (creature speech)
# probe-happiness-line.py
import re

for ed in ['frank-84.txt', 'frank-41445.txt']:
    raw = open('/Users/curtisfox/agentworld/sources/gothic-thread/' + ed,
               encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
    n = re.sub(r'\s+', ' ', raw)
    for pat in ['increase of happiness', 'happiness increased', 'increase my happiness',
                'virtuous and happy']:
        i = n.find(pat)
        if i != -1:
            key = n[i:i+40]
            pat2 = re.escape(key[:25]).replace(r'\ ', r'\s+')
            m = re.search(pat2, raw)
            line = raw.count('\n', 0, m.start()) + 1 if m else '??'
            print(ed, '|', pat, '| line', line, '| ctx:', n[max(0,i-120):i+160])
    # also: the Make me happy line
    i = n.find('Make me happy')
    if i != -1:
        key = n[i:i+30]
        pat2 = re.escape(key[:20]).replace(r'\ ', r'\s+')
        m = re.search(pat2, raw)
        line = raw.count('\n', 0, m.start()) + 1 if m else '??'
        print(ed, '| Make me happy | line', line, '| ctx:', n[max(0,i-100):i+120])