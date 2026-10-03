#!/usr/bin/env python3
"""Check whether brassier-nihil-unbound.pdf is the full book or a sample.

10 pages + 1.6MB suggests a preview. Extract text + count pages + look for
the charnelhouse URL stamp, per the fetch-discipline law: verify title and
coverage BEFORE any claim enters the log.
"""
import re, zlib, sys

raw = open('brassier-nihil-unbound.pdf', 'rb').read()
print('bytes:', len(raw))

# Count page objects
pages = len(re.findall(rb'/Type\s*/Page\b', raw))
print('page objects:', pages)

# Extract all FlateDecode streams and pull text-ish content
texts = []
for m in re.finditer(rb'stream\r?\n(.*?)endstream', raw, re.S):
    chunk = m.group(1)
    try:
        out = zlib.decompress(chunk)
    except Exception:
        continue
    # look for text-showing operators or literal strings
    if b'Tj' in out or b'TJ' in out:
        texts.append(out)
print('streams with text operators:', len(texts))

blob = b'\n'.join(texts)
# crude string extraction from Tj/TJ arrays
strings = [s.decode('latin-1', 'replace') for s in re.findall(rb'\((.*?)\)\s*Tj', blob, re.S)]
joined = ' '.join(strings)
print('Tj strings:', len(strings), 'chars:', len(joined))
print('--- first 1200 chars ---')
print(joined[:1200])
print('--- last 600 chars ---')
print(joined[-600:])