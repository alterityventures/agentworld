# fetch Harper's "Another Day" and Siren full lyrics (transcription sources), + TTC "Kangaroo" details
# fetch-lyric-sources2.py — run via urllib inside python (NOT subprocess)
import urllib.request

targets = [
    ("another-day-lyrics.txt",
     "https://www.lyricsweb.com/song/tim-buckley/tim-buckley-song-to-the-siren"),
]
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
for name, url in targets:
    try:
        req = urllib.request.Request(url, headers=UA)
        t = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
        open(base + name, 'w').write(t)
        print(name, len(t), 'OK')
    except Exception as e:
        print(name, 'FAIL', e)