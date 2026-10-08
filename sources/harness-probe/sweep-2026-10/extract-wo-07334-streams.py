"""extract-wo-07334-streams.py — cron run 66: zlib-decode PDF text streams
for 2610.07334v1 (two-route verification protocol). Output: space-collapsed
raw stream text; page markers kept.
"""
import re, zlib, io

SRC = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/2610.07334-v1.pdf'
OUT = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/wo-07334-raw-streams.txt'

data = open(SRC, 'rb').read()
print('PDF bytes:', len(data))

# find all stream...endstream blocks
chunks = re.findall(rb'stream\r?\n(.*?)endstream', data, flags=re.S)
print('stream blocks:', len(chunks))

texts = []
ndecoded = 0
for c in chunks:
    try:
        d = zlib.decompress(c)
    except Exception:
        continue
    ndecoded += 1
    # extract text-show operators
    parts = []
    for m in re.finditer(rb'\((?:\\.|[^\\()])*\)|BT|ET|Td|TD|Tm|TJ|Tj', d):
        s = m.group(0)
        if s in (b'BT', b'ET', b'Td', b'TD', b'Tm', b'TJ', b'Tj'):
            parts.append(b'\n')
        else:
            body = s[1:-1]
            # unescape PDF string escapes
            body = body.replace(b'\\(', b'(').replace(b'\\)', b')').replace(b'\\\\', b'\\')
            parts.append(body)
    t = b''.join(parts).decode('latin-1', errors='replace')
    if t.strip():
        texts.append(t)

print('decoded streams:', ndecoded, 'with text:', len(texts))
full = '\n'.join(texts)
# collapse whitespace (the standard space-collapsed form used by the campaign)
full_flat = re.sub(r'\s+', ' ', full)
out = full + '\n\n=== SPACE-COLLAPSED ===\n\n' + full_flat
open(OUT, 'w', encoding='utf-8').write(out)
print('written:', len(out), 'chars ->', OUT)
# quick sanity: version stamp present?
print('v1 stamp in streams:', full.count('2610.07334v1'))
print('17 question types present:', '17 oracle question types' in full_flat)