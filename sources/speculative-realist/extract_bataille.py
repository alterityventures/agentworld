#!/usr/bin/env python3
"""Extract text from bataille-visions-of-excess.pdf (archive.org scan of the
1985 Stoekl translation, U Minnesota Press). Route: pdftotext if available,
else zlib stream extraction. Then locate The Notion of Expenditure (pp.116-129)
and the key solar/excess passages."""
import re, zlib, subprocess, os

src = 'bataille-visions-of-excess.pdf'
out = 'bataille-visions-of-excess.txt'

# try pdftotext first
if subprocess.run(['which', 'pdftotext'], capture_output=True).returncode == 0:
    r = subprocess.run(['pdftotext', src, out], capture_output=True)
    print('pdftotext rc:', r.returncode)
else:
    print('no pdftotext, using stream route')
    raw = open(src, 'rb').read()
    parts = []
    for m in re.finditer(rb'stream\r?\n(.*?)endstream', raw, re.S):
        try:
            d = zlib.decompress(m.group(1))
            if b'Tj' in d or b'TJ' in d:
                parts.append(d)
        except Exception:
            pass
    print('text streams:', len(parts))
    # Tj extraction like before
    txt = []
    for p in parts:
        for mm in re.finditer(rb'\(((?:[^()\\]|\\.)*)\)\s*Tj', p):
            txt.append(mm.group(1).decode('latin-1', 'replace'))
    blob = ' '.join(txt)
    open(out, 'w').write(blob)
    print('chars via streams:', len(blob))

if os.path.exists(out):
    blob = open(out).read()
    print('total chars:', len(blob))
    for phrase in ['Notion of Expenditure', 'limitless loss', 'excess energy',
                   'solar', 'radiation', 'potlatch', 'accursed share',
                   'luxuriant', 'squander', 'sacrifice', 'glorious']:
        print(f"{phrase!r}: {blob.count(phrase)}")