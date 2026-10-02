import json, os
BASE = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main')
data = BASE + '/bot/consensus-data'
defs = BASE + '/definitions'
slugs = set()
for f in os.listdir(data):
    if f.endswith('.json'):
        slugs.add(json.load(open(os.path.join(data, f)))['slug'])
tiers = json.load(open(BASE + '/bot/tiers.json'))['assignments']
un = sorted(slugs - set(tiers))
for s in un:
    p = os.path.join(defs, s + '.md')
    first = ''
    if os.path.exists(p):
        for line in open(p):
            line = line.rstrip()
            if line and not line.startswith('#') and not line.startswith('**') and not line.startswith('*'):
                first = line
                break
    print(f"{s:44s} | {first[:110]}")