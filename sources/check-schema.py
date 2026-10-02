import json, os
os.chdir(os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/consensus-data'))
files = sorted(f for f in os.listdir('.') if f.endswith('.json'))
print(len(files), 'rating files')
slugs = set()
models = set()
missing_model = 0
for fn in files:
    d = json.load(open(fn))
    if 'slug' not in d or 'rounds' not in d:
        print('BAD FILE:', fn)
        continue
    slugs.add(d['slug'])
    for rnd in d['rounds']:
        for r in rnd.get('ratings', {}).values():
            if 'recognition' not in r:
                missing_model += 1
                continue
            models.add(r.get('model'))
            assert r.get('timestamp'), (fn, 'rating without ts')
print('slugs:', len(slugs))
print('models:', sorted(models))
print('rating entries missing recognition:', missing_model)
# tier map coverage of slugs
tiers = json.load(open(os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/tiers.json')))['assignments']
print('tier-assigned:', len(tiers), ' rated:', len(slugs), ' overlap:', len(set(tiers) & slugs))
print('tiered-but-unrated:', sorted(set(tiers) - slugs)[:10])
print('rated-but-untiered:', sorted(slugs - set(tiers))[:15])