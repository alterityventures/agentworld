"""pin-2601-10387-release-r132.py — RUN 132: pin the assistant-axis
release facts (the D92 registration's own artifacts): the README (the
paper's released pipeline face) + the package tree listing, byte-
persisted; the release watch legs registered for future citation
passes."""
import json
import os
import urllib.request
import urllib.error
import datetime

OUT = ('/Users/curtisfox/agentworld/sources/harness-probe/'
       'sweep-2026-10/lu-assistant-axis-release-r132.json')
HERE = ('/Users/curtisfox/agentworld/sources/harness-probe/'
        'sweep-2026-10')
flog = []


def get(url):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'agentworld-research-watch/1.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            flog.append({'url': url, 'status': r.status,
                         'bytes': len(body),
                         'ts': datetime.datetime.utcnow().isoformat() + 'Z'})
            return r.status, body
    except urllib.error.HTTPError as e:
        flog.append({'url': url, 'status': e.code, 'bytes': 0,
                     'ts': datetime.datetime.utcnow().isoformat() + 'Z'})
        return e.code, b''
    except Exception as e:
        flog.append({'url': url, 'status': 'ERR', 'err': repr(e)[:120],
                     'ts': datetime.datetime.utcnow().isoformat() + 'Z'})
        return None, b''


out = {'run': 132, 'fetch_log': flog}

# 1. the repo meta (pushed_at + created_at + stars — the release watch legs)
s1, b1 = get('https://api.github.com/repos/safety-research/assistant-axis')
if s1 == 200:
    d1 = json.loads(b1)
    out['repo_meta'] = {'full_name': d1['full_name'],
                        'created_at': d1['created_at'],
                        'pushed_at': d1['pushed_at'],
                        'stars': d1['stargazers_count'],
                        'forks': d1['forks_count'],
                        'default_branch': d1['default_branch'],
                        'description': d1.get('description', '')[:400]}
else:
    out['repo_meta'] = {'status': s1}

# 2. the contents listing (the tree sha + entry names — the byte-watch form)
s2, b2 = get('https://api.github.com/repos/safety-research/'
             'assistant-axis/contents')
if s2 == 200:
    entries = json.loads(b2)
    out['tree_watch'] = {
        'status': s2,
        'n_entries': len(entries),
        'names': [e['name'] for e in entries],
        'root_shas': {e['name']: e.get('sha') for e in entries
                      if e.get('sha')},
    }
else:
    out['tree_watch'] = {'status': s2}

# 3. the README (the release face; byte-persisted)
s3, b3 = get('https://raw.githubusercontent.com/safety-research/'
             'assistant-axis/master/README.md')
if s3 == 200:
    open(os.path.join(HERE, 'lu-assistant-axis-README-r132.md'),
         'wb').write(b3)
    out['readme'] = {'status': s3, 'bytes': len(b3),
                     'persisted': 'lu-assistant-axis-README-r132.md'}
else:
    out['readme'] = {'status': s3}

out['fetches'] = len(flog)
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('run', 'repo_meta', 'tree_watch',
                                      'readme', 'fetches')}, indent=1))
print('pinned ->', OUT)