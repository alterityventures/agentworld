import json
d = json.load(open('/Users/curtisfox/agentworld/sources/will-thread/pg-989-lines.json')) if False else None
# index the letter of Spinoza to Schuller (the stone paragraph) inside
# the Gutenberg Theologico-Political Treatise + Correspondence file
txt = open('/Users/curtisfox/agentworld/sources/will-thread/pg-989.txt', 'r', errors='replace').read()
hits = []
for kw in ['round it', 'the stone which', 'Suppose', 'conceives']:
    idx = 0
    while True:
        i = txt.find(kw, idx)
        if i == -1: break
        hits.append((kw, i, txt[max(0,i-200):i+300].replace('\n',' ')))
        idx = i + 1
for kw, i, ctx in hits[:12]:
    print('---', kw, i)
    print(ctx[:420])