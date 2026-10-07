# find the 1818 cottage-virtue passage (should exist; find exact line)
# probe-1818-virtue.py
import re

raw = open('/Users/curtisfox/agentworld/sources/gothic-thread/frank-41445.txt',
           encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
n = re.sub(r'\s+', ' ', raw)
i = n.find('become acquainted with my admiration')
if i == -1:
    i = n.find('their amiable and benevolent dispositions')
print('pos:', i)
if i != -1:
    # map back to raw via progressive find
    key = n[i:i+60]
    j = 0
    line = None
    # scan raw for a whitespace-tolerant match
    pat = re.escape(key[:30]).replace(r'\ ', r'\s+')
    m = re.search(pat, raw)
    print('key:', key)
    if m:
        line = raw.count('\n', 0, m.start()) + 1
    print('line:', line)
    ctx = n[max(0, i-100):i+250]
    print('ctx:', ctx)