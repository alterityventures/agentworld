"""extract-wo-07334-streams4.py — FINAL extractor: lit + hex operands, all
BT-containing streams, ligature escapes preserved as \0NN for the verifier's
decode pass. Overwrites wo-07334-raw-streams.txt.
"""
import re, zlib

SRC = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/2610.07334-v1.pdf'
OUT = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/wo-07334-raw-streams.txt'

data = open(SRC, 'rb').read()
chunks = re.findall(rb'stream\r?\n(.*?)endstream', data, flags=re.S)

texts = []
for i, c in enumerate(chunks):
    try:
        d = zlib.decompress(c)
    except Exception:
        continue
    if b'BT' not in d:
        continue
    parts = []
    for m in re.finditer(rb'\((?:\\.|[^\\()])*\)|<[0-9A-Fa-f\s]+>', d):
        s = m.group(0)
        if s.startswith(b'('):
            body = s[1:-1]
            body = body.replace(b'\\(', b'(').replace(b'\\)', b')').replace(b'\\\\', b'\\')
            parts.append(body)
        else:
            hx = re.sub(rb'\s', b'', s[1:-1])
            try:
                parts.append(bytes.fromhex(hx.decode()))
            except Exception:
                parts.append(b'~')
        parts.append(b' ')
    t = b' '.join(b''.join(parts).split()).decode('latin-1', errors='replace')
    if len(t) > 20:
        texts.append(t)

full = '\n\n=== STREAM BOUNDARY ===\n\n'.join(texts)
flat = re.sub(r'\s+', ' ', full)
open(OUT, 'w', encoding='utf-8').write(full + '\n\n=== SPACE-COLLAPSED ===\n\n' + flat)
print(f'{len(texts)} text streams kept, flat={len(flat)} chars')
for p in ['Is this model trained', 'dead neurons', 'Weight Oracles', '0.93', '0.81',
          'rather than specific backdoor triggers', 'reading raw absolute weights',
          '2K parameters', 'rotating pool of 60 models', '17 fixed question types']:
    print(f'{p!r:45s} flat={flat.count(p):4d}')