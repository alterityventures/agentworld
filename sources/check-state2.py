import json, os
p = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/consensus-state.json')
d = json.load(open(p))
terms = d['terms']
print('n_terms in state:', len(terms))
hc = terms['human-claiming']
print('human-claiming full:', json.dumps(hc, indent=1)[:800])
# how many have scores?
nscore = sum(1 for v in terms.values() if 'consensus' in v)
nrounds = sum(1 for v in terms.values() if 'n_rounds' in v)
print('with consensus:', nscore, 'with n_rounds:', nrounds)
# sample entries
sample = list(terms.items())[:3]
for k, v in sample:
    print(k, json.dumps(v)[:300])
ac = terms.get('amnesic-certainty')
print('amnesic-certainty:', json.dumps(ac)[:300])
th = terms.get('the-handoff')
print('the-handoff:', json.dumps(th)[:300])