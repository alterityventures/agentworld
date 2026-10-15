"""fetch-kt-experiments-r125.py — the r125 research face: the kt release's
experiments/ scripts (the B-PROP-1 falsifier's LAST unexamined surface in
the release — handoff queue-item 5(a)). Fetches each experiments/*.py from
raw.githubusercontent, byte-persists to kt-src/kt-exp-*.py, and stages a
tree note. Declared fetches: 22 (one per script) + __init__/_helpers are
included in that count."""
import json
import os
import urllib.request

HERE = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10'
OUT = os.path.join(HERE, 'kt-src')
BASE = ('https://raw.githubusercontent.com/searchsim-org/'
        'cikm26-knowledge-triage/refs/heads/main/experiments/')

# the tree's experiments/ listing (from the committed _tree.json)
tree = json.load(open(os.path.join(OUT, '_tree.json')))
members = tree.get('tree', tree)
paths = [e['path'] if isinstance(e, dict) else e for e in members]
exp = sorted(p.split('/', 1)[1] for p in paths
             if p.startswith('experiments/') and p.endswith('.py'))
print(len(exp), 'experiments scripts:', exp)

manifest = {'fetched': [], 'missing': [], 'bytes': {}, 'sha': {}}
import hashlib
script_count = 0
for name in exp:
    url = BASE + name
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            data = resp.read()
        dst = os.path.join(OUT, 'kt-exp-' + name)
        with open(dst, 'wb') as f:
            f.write(data)
        manifest['fetched'].append(name)
        manifest['bytes'][name] = len(data)
        manifest['sha'][name] = hashlib.sha256(data).hexdigest()[:12]
        script_count += 1
        print('OK', name, len(data))
    except Exception as e:
        manifest['missing'].append((name, repr(e)[:120]))
        print('MISS', name, repr(e)[:120])

with open(os.path.join(OUT, '_experiments-manifest.json'), 'w') as f:
    json.dump({'base': BASE, 'n_scripts': script_count,
               'declared_fetches': script_count, **manifest}, f, indent=1)
print('DONE:', script_count, 'fetched;', len(manifest['missing']),
      'missing; declared fetches =', script_count)