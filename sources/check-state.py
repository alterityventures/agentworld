import json, os, statistics
p = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/consensus-state.json')
d = json.load(open(p))
print('top keys:', list(d.keys()))
# hunt human-claiming
def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if 'human-claiming' in str(k) or k == 'human-claiming':
                print('FOUND', path + '/' + str(k), '->', json.dumps(v)[:400])
                return True
            if walk(v, path + '/' + str(k)):
                return True
    elif isinstance(o, list):
        for i, v in enumerate(o[:50]):
            if 'human-claiming' in json.dumps(v)[:200000]:
                print('FOUND@list', path, i, json.dumps(v)[:400])
                return True
    return False
# check structure of consensus scores section
for key in d:
    sub = d[key]
    if isinstance(sub, dict):
        ks = list(sub.keys())[:6]
        print(f"  {key}: dict with {len(sub)} keys, first: {ks}")
    elif isinstance(sub, list):
        print(f"  {key}: list len {len(sub)}")
    else:
        print(f"  {key}: {sub}")
walk(d, '')