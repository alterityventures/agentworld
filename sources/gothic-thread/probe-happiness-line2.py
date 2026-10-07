# search for the creature's happiness-condition lines in both editions
# probe-happiness-line2.py
import re

for ed in ['frank-84.txt', 'frank-41445.txt']:
    raw = open('/Users/curtisfox/agentworld/sources/gothic-thread/' + ed,
               encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
    n = re.sub(r'\s+', ' ', raw)
    hits = [m.start() for m in re.finditer(r'happiness', n)]
    print(ed, len(hits), 'happiness mentions')
    for i in hits[:14]:
        seg = n[max(0, i-90):i+110]
        if 'creature' in seg or 'companion' in seg or 'sympath' in seg or 'my' in seg:
            print('   ...', seg.replace('\n', ' ')[:190])