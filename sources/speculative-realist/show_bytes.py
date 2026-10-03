#!/usr/bin/env python3
"""find() on bytes returned -1 (empty slices) — the text is UTF-8 and
'naive' has curly quotes. Search with the raw anchor INCLUDING the
high-byte chars by searching a pure-ASCII window first."""
raw = open('brassier-nihil-unbound-clean.txt', 'rb').read()
i = raw.find(b'acceptation')
print('acceptation at', i)
if i >= 0:
    print('B1 window:', raw[i-60:i+60])
j = raw.find(b'wakingdream')
print('wakingdream at', j)
if j >= 0:
    print('B8 window:', raw[j-70:j+20])
k = raw.find(b'deservestobecelebrated')
print('deservestobecelebrated at', k)
if k >= 0:
    print('B2 window:', raw[k-80:k+140])