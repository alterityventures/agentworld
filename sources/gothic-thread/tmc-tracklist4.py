# extract the full side-one tracklist params verbatim (title/writer/arranger per track)
# tmc-tracklist4.py
import re, html

h = open('/Users/curtisfox/agentworld/sources/gothic-thread/itll-end-in-tears.txt',
         encoding='utf-8', errors='replace').read()
i = h.find('"headline":{"wt":"Side one"}')
chunk = h[i:i + 3600]
txt = html.unescape(re.sub(r'<[^>]+>', ' ', chunk))
txt = re.sub(r'\s+', ' ', txt)
print(txt[:1800])