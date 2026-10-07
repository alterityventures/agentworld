# fetch remaining sources: goth-subculture wiki, Guardian 4AD review; then clean all
# clean-fetches3.py
import re, html, os, urllib.request

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}

def clean(path):
    h = open(path, encoding='utf-8', errors='replace').read()
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<style.*?</style>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<[^>]+>', '\n', h)
    t = html.unescape(h)
    t = re.sub(r'\n{2,}', '\n', t)
    t = re.sub(r'[ \t]{2,}', ' ', t)
    return t

pairs = [
    ("goth-sub-wiki.txt", "goth-sub-wiki.clean.txt"),
    ("guardian-4ad-review.txt", "guardian-4ad-review.clean.txt"),
    ("hannaham-exa.txt", "hannaham-exa.clean.txt"),
]
for src, outname in pairs:
    p = os.path.join(base, src)
    if os.path.exists(p):
        t = clean(p)
        open(os.path.join(base, outname), 'w', encoding='utf-8').write(t)
        print(f'{src}: {len(t)} chars')

g = open(os.path.join(base, 'guardian-4ad-review.clean.txt'), encoding='utf-8').read()
i = g.find('4AD was a church')
print(guardian_snippet := g[max(0, i-400):i+400] if i != -1 else 'church line not found')