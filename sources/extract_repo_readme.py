#!/usr/bin/env python3
"""Extract README rendered text from archived repo root page — try both snapshots, generic strategies."""
import json
import os
import re
import html as htmllib

BASE = os.path.dirname(os.path.abspath(__file__))

for name in ['repo-20260417.html', 'repo-20260301.html']:
    path = os.path.join(BASE, 'wayback-lexicon', name)
    raw = open(path, encoding='utf-8', errors='replace').read()
    # Strategy A: react-app embeddedData blob.richText
    m = re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.+?)</script>', raw, re.S)
    if m:
        try:
            payload = json.loads(m.group(1))
            blob = payload.get('payload', {}).get('blob', {})
            rich = blob.get('richText', '')
            if rich:
                text = re.sub(r'<[^>]+>', '\n', htmllib.unescape(rich))
                text = re.sub(r'\n{3,}', '\n\n', text).strip()
                print(f'=== {name}: richText, {len(text)} chars ===')
                print(text[:3500])
                out = os.path.join(BASE, 'wayback-lexicon/repo-README.txt')
                open(out, 'w').write(text)
                raise SystemExit(0)
        except SystemExit:
            raise
        except Exception as e:
            print(f'{name}: strategy A failed: {e}')
    # Strategy B: any markdown-body article in raw page
    m = re.search(r'<article[^>]*class="[^"]*markdown-body[^"]*"[^>]*>(.*?)</article>', raw, re.S)
    if m:
        text = re.sub(r'<[^>]+>', '\n', htmllib.unescape(m.group(1)))
        text = re.sub(r'\n{3,}', '\n\n', text).strip()
        print(f'=== {name}: article, {len(text)} chars ===')
        print(text[:3500])
        out = os.path.join(BASE, 'wayback-lexicon/repo-README.txt')
        open(out, 'w').write(text)
        break
    # Strategy C: README.md rendered fragment anywhere
    m = re.search(r'\\u003carticle class=\\"markdown-body[^"]*\\"[^>]*\\u003e(.*?)\\u003c/article\\u003e', raw, re.S)
    if m:
        frag = m.group(1)
        text = re.sub(r'\\u003c[^\\]*?\\u003e', '\n', frag)
        text = text.replace('\\"', '"').replace('\\\\n', '\n')
        text = htmllib.unescape(text)
        print(f'=== {name}: escaped article fragment, {len(text)} chars ===')
        print(text[:3500])
        break
    print(f'{name}: no strategy matched')