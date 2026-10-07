# tracklisting: find the LAST "Track listing" heading (the section, not the TOC)
# tmc-tracklist2.py
import re, html

h = open('/Users/curtisfox/agentworld/sources/gothic-thread/itll-end-in-tears.txt',
         encoding='utf-8', errors='replace').read()
idx = [m.start() for m in re.finditer(r'Track listing', h)]
print('positions:', idx[-3:])
i = idx[-1]
chunk = h[i:i + 14000]
txt = html.unescape(re.sub(r'<[^>]+>', '|', chunk))
txt = re.sub(r'\|+', '|', txt)
print(txt[:3000])