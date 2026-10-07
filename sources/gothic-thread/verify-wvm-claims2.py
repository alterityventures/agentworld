# resolve the 4 FAILs from verify-wvm-claims.py — check the exact raw text
# verify-wvm-claims2.py
import re

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
n18raw = open(base + 'frank-41445.txt', encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
ntmc = open(base + 'itll-end-in-tears.clean.txt', encoding='utf-8').read()
njorg = open(base + 'intertheory-jorgensen.txt', encoding='utf-8', errors='replace').read()
norm = lambda s: re.sub(r'\s+', ' ', s)
n18 = norm(n18raw)

# 1. 'indelible' appears where in 1818?
for m in re.finditer(r'indelible', n18raw):
    line = n18raw.count('\n', 0, m.start()) + 1
    ctx = re.sub(r'\s+', ' ', n18raw[m.start()-120:m.start()+80])
    print(f"1818 'indelible' at line {line}: ...{ctx}...")
i = n18raw.find('rendered mine ineff')
if i != -1:
    line = n18raw.count('\n', 0, i) + 1
    print(f"1818 'rendered mine ineff...' at line {line}: ...{re.sub(chr(10), ' ', n18raw[max(0,i-80):i+120])}...")

# 2. the 1818 accursed/cursed creator wording
for m in re.finditer(r'[Cc]ursed creator', n18raw):
    line = n18raw.count('\n', 0, m.start()) + 1
    ctx = re.sub(r'\s+', ' ', n18raw[m.start()-60:m.start()+60])
    print(f"1818 creator-curse line {line}: ...{ctx}...")

# 3. Siren single date in TMC album page
for m in re.finditer(r'debut single', ntmc):
    ctx = re.sub(r'\s+', ' ', ntmc[max(0, m.start()-120):m.start()+120])
    print("TMC:", ctx[:200])

# 4. jorgensen: the exact lingchi-published-in phrasing
for m in re.finditer(r'published in', njorg):
    ctx = re.sub(r'\s+', ' ', njorg[max(0, m.start()-160):m.start()+160])
    print("JORG:", ctx[:260])