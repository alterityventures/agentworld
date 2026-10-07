# strip fetched HTML pages down to readable text (one .clean.txt per fetch)
# clean-fetches.py
import re, html, os

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'

def clean(path):
    h = open(path, encoding='utf-8', errors='replace').read()
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<style.*?</style>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<[^>]+>', '\n', h)
    t = html.unescape(h)
    t = re.sub(r'\n{2,}', '\n', t)
    t = re.sub(r'[ \t]{2,}', ' ', t)
    return t

names = ['tmc', 'siren-wiki', 'kangaroo-wiki', 'itll-end-in-tears', 'v23',
         'cocteau-twins', 'dead-can-dance', 'film-1931', 'vaughan-oliver',
         'the-trinity-session', 'wiki-bataille', 'wiki-speranza-gaze',
         'wiki-victor-frankenstein', 'leguin-carrier-bag', 'debord-society',
         'bataille-larmes', 'witness-wiktionary']
for f in names:
    p = os.path.join(base, f + '.txt')
    if os.path.exists(p):
        t = clean(p)
        out = os.path.join(base, f + '.clean.txt')
        open(out, 'w', encoding='utf-8').write(t)
        print(f'{f}: {len(t)} chars')