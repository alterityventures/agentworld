# side-one track table (the part cut off above) + original-writer credits per track
# tmc-tracklist3.py
import re, html

h = open('/Users/curtisfox/agentworld/sources/gothic-thread/itll-end-in-tears.txt',
         encoding='utf-8', errors='replace').read()
i = 145000
chunk = h[i:i + 4200]
txt = html.unescape(re.sub(r'<[^>]+>', '|', chunk))
txt = re.sub(r'\|+', '|', txt)
print(txt[:2600])