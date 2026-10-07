# locate the witness-impossible vocabulary + frisson + carrier-bag mentions in NOTES.md
# probe-notes-vocabulary.py
import re

n = open('/Users/curtisfox/agentworld/NOTES.md', encoding='utf-8').read()
patterns = [
    ("carrier-bag", 8),
    ("frisson", 12),
    ("witness-impossible", 8),
    ("bulk - witness", 6),
    ("bulk − witness", 6),
    ("residual", 4),
    ("composing the residual", 6),
    ("spectacle", 4),
    ("manufacture", 6),
    ("basilisk", 4),
    ("fourfold wing", 4),
    ("amelioration", 4),
]
for pat, k in patterns:
    hits = [m.start() for m in re.finditer(re.escape(pat), n)]
    print(f"{pat!r}: {len(hits)} hits")
    for i in hits[:k]:
        line = n.count('\n', 0, i) + 1
        ctx = ' '.join(n[i-60:i+60].split('\n')[1:2] or [''])
        ctx = re.sub(r'\s+', ' ', n[i-70:i+70])
        print(f"    line {line:6d}: ...{ctx[:130]}...")