"""pin-latentcompaction-r127.py — the run 127 research-pin script: parse
the three GitHub captures (search + repo + tree) and the kt fork watch
capture; emit the census that decides B-PROP-1's NEW CELL status (the
latent-compaction repo: does any released module wire preservation /
importance telemetry into a model-facing channel?) and the kt wire-fork
watch verdict. All captures byte-persisted committed."""
import json
import os

HERE = ('/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10')

# ---- 1. the search capture: total_count + names ----
s = json.load(open(os.path.join(HERE, 'gh-repo-watch-latentcompaction-r127.json')))
print('search total_count:', s.get('total_count'))
names = [i['full_name'] for i in s.get('items', [])]
for n in names[:10]:
    print('  hit:', n)

# ---- 2. the repo record ----
r = json.load(open(os.path.join(HERE, 'gh-repo-latentcompaction-r127.json')))
print('\nrepo full_name:', r.get('full_name'))
print('  created_at:', r.get('created_at'))
print('  pushed_at:', r.get('pushed_at'))
print('  stars:', r.get('stargazers_count'))
print('  default_branch:', r.get('default_branch'))
print('  description:', repr(r.get('description')))

# ---- 3. the tree: module census + wire census needles ----
t = json.load(open(os.path.join(HERE, 'gh-repo-latentcompaction-tree-r127.json')))
items = t if isinstance(t, dict) else {}
entries = [e for e in items.get('message', [None])] if 'message' in items else None
if 'message' in items:
    print('\nTREE FETCH ERROR:', items['message'])
else:
    tree = items.get('tree', [])
    print('\ntree entries:', len(tree))
    names = [e['path'] for e in tree]
    for n in names:
        print('  -', n)