# fetch Hannaham goth-glorification essay text (enotes walled; try archive + other routes)
# fetch-hannaham.py
import urllib.request, re, html

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
urls = [
    ("hannaham-exa.txt", "https://exa.ai/library/publication/8f1zknlq6yk"),
    ("goth-sub-wiki.txt", "https://en.wikipedia.org/wiki/Goth_subculture"),
]
for name, url in urls:
    try:
        req = urllib.request.Request(url, headers=UA)
        t = urllib.request.urlopen(req, timeout=35).read().decode('utf-8', 'replace')
        open(base + name, 'w').write(t)
        print(name, len(t), 'OK')
    except Exception as e:
        print(name, 'FAIL', e)