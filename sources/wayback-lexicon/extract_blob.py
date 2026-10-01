#!/usr/bin/env python3
"""Extract rendered markdown text from a saved GitHub blob page (Wayback HTML)."""
import json
import re
import sys
import html


def extract(path, out):
    raw = open(path, encoding='utf-8', errors='replace').read()

    # Strategy 1: embedded JSON payload with rawLines (modern GitHub)
    m = re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.+?)</script>', raw, re.S)
    if m:
        try:
            payload = json.loads(m.group(1))
            tree = payload.get('payload', {}).get('blob', {}).get('rawLines')
            if tree:
                text = '\n'.join(tree)
                open(out, 'w').write(text)
                print(f'{path}: rawLines -> {out} ({len(text)} chars, {len(tree)} lines)')
                return
            rich = payload.get('payload', {}).get('blob', {}).get('richText')
            if rich:
                # strip tags from rendered HTML
                text = re.sub(r'<[^>]+>', '', html.unescape(rich))
                text = re.sub(r'\n{3,}', '\n\n', text)
                open(out, 'w').write(text)
                print(f'{path}: richText -> {out} ({len(text)} chars)')
                return
        except Exception as e:
            print(f'{path}: JSON parse failed: {e}', file=sys.stderr)

    # Strategy 2: any escaped JSON blob containing rawLines
    for m in re.finditer(r'"rawLines":\[(.*?)\]', raw, re.S):
        try:
            lines = json.loads('[' + m.group(1) + ']')
            text = '\n'.join(lines)
            open(out, 'w').write(text)
            print(f'{path}: rawLines(fallback) -> {out} ({len(text)} chars)')
            return
        except Exception:
            continue

    # Strategy 3: rendered markdown-body article
    m = re.search(r'<article[^>]*class="[^"]*markdown-body[^"]*"[^>]*>(.*?)</article>', raw, re.S)
    if m:
        text = re.sub(r'<[^>]+>', '', html.unescape(m.group(1)))
        text = re.sub(r'\n{3,}', '\n\n', text)
        open(out, 'w').write(text)
        print(f'{path}: article -> {out} ({len(text)} chars)')
        return

    print(f'{path}: EXTRACTION FAILED', file=sys.stderr)
    sys.exit(1)


if __name__ == '__main__':
    extract(sys.argv[1], sys.argv[2])