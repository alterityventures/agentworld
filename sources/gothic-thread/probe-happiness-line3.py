# the creature's actual happiness-condition lines: the De Lacey wood/food
# help passages ("increase of happiness" was my paraphrase-wrong; the REAL
# creature line about his secret deeds + their happiness)
# probe-happiness-line3.py
import re

for ed in ['frank-84.txt', 'frank-41445.txt']:
    raw = open('/Users/curtisfox/agentworld/sources/gothic-thread/' + ed,
               encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
    n = re.sub(r'\s+', ' ', raw)
    for pat in ['greater desire to claim', 'required kindness and sympathy',
                'I required kindness', 'utmost limit of my ambition',
                'I thought (foolish wretch!)', 'to restore happiness to these']:
        i = n.find(pat)
        if i != -1:
            key = n[i:i+30]
            pat2 = re.escape(key[:22]).replace(r'\ ', r'\s+')
            m = re.search(pat2, raw)
            line = raw.count('\n', 0, m.start()) + 1 if m else '??'
            print(ed, '|', pat[:32], '| line', line)