# extract the Etymology section: locate by section heading id, then strip tags
# probe-witness-etym2.py
import re, html

h = open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-wiktionary.txt',
         encoding='utf-8', errors='replace').read()

# The English etymology section: find '<h3 ... id="Etymology"' variants
candidates = [m.start() for m in re.finditer(r'id="Etymology"', h)]
print("etymology heading positions:", candidates[:5])

# take text after the LAST heading marker but only ~2500 chars, strip tags
for pos in candidates:
    chunk = h[pos:pos + 4000]
    text = html.unescape(re.sub(r'<[^>]+>', ' ', chunk))
    text = re.sub(r'\s+', ' ', text)
    if 'Old English' in text or 'witnes' in text:
        print("=" * 60)
        print(text[:1100])