#!/opt/homebrew/bin/python3.14
"""peek-streams.py — inspect the operator form inside the texty streams."""
import re, zlib
data = open('singh-26242-v2.pdf', 'rb').read()
n = 0
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end(); end = data.find(b'endstream', start)
    if end == -1:
        continue
    raw = data[start:end]
    try:
        dec = zlib.decompress(raw)
    except Exception:
        continue
    if dec.count(b'Tj') + dec.count(b'TJ') > 0:
        n += 1
        if n <= 4 or 40 <= n <= 48:
            print(f'=== stream {n} len {len(dec)} ===')
            print(dec[:700].decode('latin-1', 'replace'))
            print()
print('total texty', n)