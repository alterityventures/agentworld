import json, os
d = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/consensus-data')
total = 0
per_model = {}
for f in sorted(os.listdir(d)):
    if not f.endswith('.json'):
        continue
    j = json.load(open(os.path.join(d, f)))
    for rnd in j.get('rounds', []):
        for r in rnd.get('ratings', {}).values():
            m = r.get('model')
            if m and 'recognition' in r:
                total += 1
                per_model[m] = per_model.get(m, 0) + 1
print('TOTAL ratings:', total)
for m, n in sorted(per_model.items(), key=lambda kv: -kv[1]):
    print(f'  {m:34s} {n}')
print('sum per-model:', sum(per_model.values()))