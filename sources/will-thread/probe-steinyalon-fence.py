import json, urllib.request, sys

def get(url, timeout=60):
    req = urllib.request.Request(url, headers={'User-Agent': 'campaign-fence-probe/1.0'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

out = {}
# GitHub repo probe
try:
    d = get('https://api.github.com/repos/Noamste21/HOT-3')
    out['repo'] = {k: d.get(k) for k in ('full_name', 'pushed_at', 'language', 'size', 'default_branch', 'created_at')}
except Exception as e:
    out['repo_error'] = repr(e)
try:
    d = get('https://api.github.com/repos/Noamste21/HOT-3/contents/')
    out['tree'] = [x.get('name') for x in d] if isinstance(d, list) else d.get('message')
except Exception as e:
    out['tree_error'] = repr(e)

# S2 citation count (one attempt, defer on 429)
try:
    d = get('https://api.semanticscholar.org/graph/v1/paper/arXiv:2602.02467?fields=citationCount,influentialCitationCount,year,externalIds,title')
    out['s2'] = d
except Exception as e:
    out['s2_error'] = repr(e)

# S2 author probes for the fence
for who, sid in [('Yalon', 'search/author?query=Steinmetz+Yalon&fields=name,paperCount,affiliations'),
                 ('Goldstein', 'search/author?query=Ariel+Goldstein+Hebrew+University&fields=name,paperCount,affiliations')]:
    key = 's2_' + who
    try:
        d = get('https://api.semanticscholar.org/graph/v1/' + sid)
        out[key] = (d.get('data') or [])[:3]
    except Exception as e:
        out[key + '_error'] = repr(e)

print(json.dumps(out, indent=1))