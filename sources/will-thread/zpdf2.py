#!/opt/homebrew/bin/python3.14
"""zpdf2.py v2 — linear PDF zlib-stream text extractor.
Fixes vs v1: (1) TJ arrays are scanned at ']TJ' (no space — the actual
pdflatex form); (2) font streams (%!PS-AdobeFont) and giant image-raster
streams (>=1MB of noise) are skipped; (3) no nested regex quantifiers
(zpdf.py's ReDoS root cause)."""
import re, zlib, sys

path = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else None
data = open(path, 'rb').read()
chunks = []
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    if end == -1:
        continue
    raw = data[start:end]
    try:
        dec = zlib.decompress(raw)
    except Exception:
        try:
            dec = zlib.decompress(raw.rstrip(b'\r\n'))
        except Exception:
            continue
    chunks.append(dec)

def texty(s):
    if not s or len(s) > 2_000_000:          # image rasters / noise
        return False
    if s[:13].lstrip() == b'%!PS-AdobeFont':  # font programs
        return False
    return b'Tj' in s[:2000000] or b'TJ' in s[:2000000]

text_streams = [c for c in chunks if texty(c)]
print(f"streams total={len(chunks)} texty={len(text_streams)}", file=sys.stderr)

outlines = []
for c in text_streams:
    s = c.decode('latin-1', 'replace')
    # --- [...(...)...]TJ arrays: linear bracket scan ---
    i = 0
    while True:
        j = s.find(']TJ', i)
        if j == -1:
            break
        k = s.rfind('[', 0, j)
        if k != -1:
            seg = s[k + 1:j]
            parts = []
            p = 0
            while True:
                a = seg.find('(', p)
                if a == -1:
                    break
                b = a + 1
                while b < len(seg):
                    ch = seg[b]
                    if ch == '\\':
                        b += 2
                        continue
                    if ch == ')':
                        break
                    b += 1
                parts.append(seg[a + 1:b])
                p = b + 1
            line = ''.join(parts)
            if line.strip():
                outlines.append(line)
        i = j + 3
    # --- (string) Tj singles: ')Tj' and ' Tj' forms ---
    i = 0
    while True:
        j = s.find(')Tj', i)
        if j == -1:
            j = s.find(') Tj', i)
        if j == -1:
            break
        k = s.rfind('(', 0, j)
        if k != -1:
            outlines.append(s[k + 1:j])
        i = j + 3

text = '\n'.join(outlines)
text = text.replace('\\(', '(').replace('\\)', ')').replace('\\\\', '\\')
print(f"pulled lines={len(outlines)} chars={len(text)}", file=sys.stderr)
if out:
    open(out, 'w').write(text)
else:
    print(text[:3000])