"""probe-transluce-pcd-page.py — extract readable text from the transluce.org/pcd demo page."""
import re, io, sys

SRC = '/tmp/transluce-pcd.html'
t = io.open(SRC, encoding='utf-8', errors='replace').read()
# capture interesting attributes first: links + demo iframe/embed hints
links = re.findall(r'href="([^"]+)"', t)
t = re.sub(r'(?s)<script.*?</script>', ' ', t)
t = re.sub(r'(?s)<style.*?</style>', ' ', t)
t = re.sub(r'(?s)<[^>]+>', ' ', t)
t = re.sub(r'\s+', ' ', t).strip()
print("=== TEXT (first 3500 chars) ===")
print(t[:3500])
print("\n=== LINKS (unique, filtered) ===")
seen = set()
for l in links:
    if l.startswith('#') or l.endswith(('.ico', '.png', '.css', '.js')):
        continue
    if l not in seen and ('github' in l or 'arxiv' in l or 'hugging' in l or 'demo' in l.lower() or 'chat' in l.lower() or 'model' in l.lower() or 'transluce' in l):
        seen.add(l)
        print(l)