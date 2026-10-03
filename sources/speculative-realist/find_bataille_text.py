#!/usr/bin/env python3
"""The Visions of Excess scan is image-only (0 text). Options: (a) the
archive.org item's _djvu.txt if present, (b) macOS Vision OCR (works
in interactive shell, traps under cron per the log), (c) read via the
archive.org text API. Try the djvu.txt first."""
import urllib.request, json

item = 'georges-bataille-visions-of-excess-selected-writings-19271939'
url = f'https://archive.org/metadata/{item}'
try:
    with urllib.request.urlopen(url, timeout=60) as r:
        meta = json.loads(r.read())
    files = meta.get('files', [])
    for f in files:
        n = f.get('name', '')
        if n.endswith(('.txt', '_djvu.txt')) or 'text' in n.lower() or n.endswith('.epub'):
            print('CANDIDATE:', n, f.get('size'))
    print('---all files---')
    for f in files:
        print(f.get('name'), f.get('size'))
except Exception as e:
    print('ERR', e)