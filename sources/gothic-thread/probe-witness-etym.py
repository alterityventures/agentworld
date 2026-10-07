# extract the Etymology section text from witness-wiktionary.txt
# probe-witness-etym.py
import re

h = open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-wiktionary.txt',
         encoding='utf-8', errors='replace').read()
i = h.find('Old English')
chunk = h[i:i + 3000] if i != -1 else 'NOT FOUND'
text = re.sub(r'<[^>]+>', ' ', chunk)
text = re.sub(r'\s+', ' ', text)
print(text[:1200])