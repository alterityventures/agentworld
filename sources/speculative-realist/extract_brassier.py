#!/usr/bin/env python3
"""Third pass: the CH stamp lives at PAGE level but appears inside pages'
text as the leftover 'Page 269' etc. The earlier stamp regex ran against the
DECOMPRESSED stream which contains the literal qxd filename only sometimes.
Use the leftover 'Page NNN' printed page numbers + stream order instead:
the PDF's content streams are in document order anyway, so simply keep
stream order, strip stamps, and print a phrase index with page numbers
recovered from 'Page NNN' leftovers."""
import re, zlib

raw = open('brassier-nihil-unbound.pdf', 'rb').read()

streams = []
for m in re.finditer(rb'stream\r?\n(.*?)endstream', raw, re.S):
    try:
        streams.append(zlib.decompress(m.group(1)))
    except Exception:
        pass

def strings_from(s):
    out = []
    for m in re.finditer(rb'\(((?:[^()\\]|\\.)*)\)\s*Tj', s):
        out.append(m.group(1))
    for m in re.finditer(rb'\[((?:[^\[\]\\]|\\.)*)\]\s*TJ', s):
        for p in re.finditer(rb'\(((?:[^()\\]|\\.)*)\)', m.group(1)):
            out.append(p.group(1))
    return out

def clean(b):
    t = b.decode('latin-1', 'replace')
    t = t.replace('\\(', '(').replace('\\)', ')').replace('\\\\', '\\')
    t = re.sub(r'\)(?:-?\d+(?:\.\d+)?)\(', '', t)
    t = t.replace('\r', ' ').replace('\\r', ' ')
    t = re.sub(r'\s+', ' ', t).strip()
    return t

pages = []
for idx, s in enumerate(streams):
    if b'Tj' not in s and b'TJ' not in s:
        continue
    strs = strings_from(s)
    text = ' '.join(clean(x) for x in strs if clean(x))
    pgnum = None
    m = re.search(r'PPL-UK_NU-Brassier_\S+\.qxd\s*\d+/\d+/2007\s*\d+:\d+\s*Page (\S+)', text)
    if m:
        pgnum = m.group(1)
    text = re.sub(r'PPL-UK_NU-Brassier_\S+\.qxd\s*\d+/\d+/2007\s*\d+:\d+\s*Page \S+', ' ', text)
    text = text.replace('This page intentionally left blank', '')
    if text:
        pages.append((idx, pgnum, text))

print('pages:', len(pages))
with open('brassier-nihil-unbound.txt', 'w') as f:
    for idx, pgnum, text in pages:
        tag = f"p.{pgnum}" if pgnum else "?"
        f.write(f"\n\n=== [stream{idx} {tag}] ===\n{text}\n")

blob = open('brassier-nihil-unbound.txt').read()
print('total chars:', len(blob))
for phrase in ['organon of extinction', 'dead already', 'will to know',
               'will to nothingness', 'There is nothing to do', 'trauma of life',
               'binding of extinction', 'meaning is', 'thanatosis', 'apoptosis',
               'Heidegger', 'Laruelle', 'Bataille', 'potlatch', 'gift']:
    print(f"{phrase!r}: {blob.count(phrase)}")