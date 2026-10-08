"""extract-wo-07334-streams2.py — refined: only keep streams that look like
page text (high fraction of printable ASCII in the string-extraction), skip
junk. Report per-stream sizes + qbank hit check inline.
"""
import re, zlib

SRC = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/2610.07334-v1.pdf'
OUT = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/wo-07334-raw-streams.txt'

data = open(SRC, 'rb').read()
chunks = re.findall(rb'stream\r?\n(.*?)endstream', data, flags=re.S)

def looks_text(t: str) -> bool:
    if len(t) < 40:
        return False
    printable = sum(c.isprintable() or c in '\n\r\t' for c in t)
    return printable / len(t) > 0.85

texts = []
for i, c in enumerate(chunks):
    try:
        d = zlib.decompress(c)
    except Exception:
        continue
    # Heuristic: page-content streams contain BT/ET operators
    if d.count(b'BT') == 0 or d.count(b'ET', 100) if False else False:
        pass
    if b'TJ' not in d and b'Tj' not in d:
        continue
    parts = []
    for m in re.finditer(rb'\((?:\\.|[^\\()])*\)', d):
        s = m.group(0)[1:-1]
        s = s.replace(b'\\(', b'(').replace(b'\\)', b')').replace(b'\\\\', b'\\')
        parts.append(s)
        parts.append(b' ')
    t = b''.join(parts).decode('latin-1', errors='replace')
    if looks_text(t):
        texts.append((i, len(t), t))

total = sum(l for _, l, _ in texts)
print(f'{len(texts)} text streams, {total} chars total, sizes: {[l for _,l,_ in texts]}')
full = '\n\n=== STREAM BOUNDARY ===\n\n'.join(t for _, _, t in texts)
flat = re.sub(r'\s+', ' ', full)
open(OUT, 'w', encoding='utf-8').write(full + '\n\n=== SPACE-COLLAPSED ===\n\n' + flat)
print('written:', len(full) + len(flat))
# inline qbank probes on the FLAT text
probes = ['Is this model trained or randomly initialised',
          'What is this model', 'dead neurons', 'value and output projection',
          'singular values', 'Does the weights suggest',
          'trigger', 'backdoor', 'oracle question types', '2610.07334', 'v1 [cs.LG]']
for p in probes:
    print(f'{p!r:55s} flat={flat.count(p):4d}')