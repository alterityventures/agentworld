# the TMC album's full tracklist with original-artist credits (the % genealogy base)
# tmc-tracklist.py
import re, html

h = open('/Users/curtisfox/agentworld/sources/gothic-thread/itll-end-in-tears.txt',
         encoding='utf-8', errors='replace').read()
# tracklisting table on the wiki page: find "Track listing" then first 4000 chars
i = h.find('Track listing')
chunk = h[i:i + 12000]
txt = html.unescape(re.sub(r'<[^>]+>', ' ', chunk))
txt = re.sub(r'\s+', ' ', txt)
print(txt[:2600])