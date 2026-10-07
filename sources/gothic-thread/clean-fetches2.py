# extend clean-fetches to the newer wiki grabs (fraser, ivo, dcd album, 4ad)
# clean-fetches2.py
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

names = ['wiki-elizabeth-fraser', 'wiki-ivo-watts-russell',
         'wiki-dead-can-dance-album', 'wiki-4ad', 'wiki-bela-lugosis-dead']
for f in names:
    p = os.path.join(base, f + '.txt')
    if os.path.exists(p):
        t = clean(p)
        open(os.path.join(base, f + '.clean.txt'), 'w', encoding='utf-8').write(t)
        print(f'{f}: {len(t)} chars')
    else:
        print(f'{f}: NOT FETCHED')