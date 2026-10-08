"""extract-wo-07334-streams3.py — add <hex> string operands + check what the
qbank table looks like in stream text. One-shot diagnostic; output only.
"""
import re, zlib

SRC = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/2610.07334-v1.pdf'
data = open(SRC, 'rb').read()
chunks = re.findall(rb'stream\r?\n(.*?)endstream', data, flags=re.S)

best = None
for c in chunks:
    try:
        d = zlib.decompress(c)
    except Exception:
        continue
    if b'BT' not in d:
        continue
    # extract BOTH (lit) and <hex> operands
    parts = []
    for m in re.finditer(rb'\((?:\\.|[^\\()])*\)|<[0-9A-Fa-f\s]+>', d):
        s = m.group(0)
        if s.startswith(b'('):
            body = s[1:-1].replace(b'\\(', b'(').replace(b'\\)', b')').replace(b'\\\\', b'\\')
            parts.append(body)
        else:
            hx = re.sub(rb'\s', b'', s[1:-1])
            try:
                parts.append(bytes.fromhex(hx.decode()))
            except Exception:
                parts.append(b'~')
        parts.append(b' ')
    t = b' '.join(b''.join(parts).split()).decode('latin-1', errors='replace')
    if 'dead neurons' in t:
        best = (len(t), t)

if best:
    print('STREAM WITH QBANK TABLE FOUND:', best[0], 'chars')
    t = best[1]
    i = t.find('Is this model trained')
    print(repr(t[i:i+2000]) if i >= 0 else 'Q1 not found; sample around dead_neurons:')
    j = t.find('dead neurons')
    print(repr(t[max(0, j-600):j+600]))
else:
    print('no stream contains qbank table prose')