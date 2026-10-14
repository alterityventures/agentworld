import urllib.request, json

# The Dingeto GitHub account hiskuDN — list repos, looking for the paper's code
base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
out = {}

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

try:
    u = get('https://api.github.com/users/hiskuDN')
    out['user'] = {'login': u.get('login'), 'created_at': u.get('created_at'),
                   'public_repos': u.get('public_repos'), 'bio': u.get('bio')}
    repos = get('https://api.github.com/users/hiskuDN/repos?per_page=100&sort=updated')
    out['repos'] = [{'name': r.get('name'), 'created_at': r.get('created_at'),
                     'pushed_at': r.get('pushed_at'), 'description': r.get('description'),
                     'language': r.get('language'), 'stars': r.get('stargazers_count'),
                     'fork': r.get('fork'), 'html_url': r.get('html_url')} for r in repos]
except Exception as e:
    out['error'] = str(e)

with open(base + 'gh-hiskudn-r116.json', 'w') as f:
    json.dump(out, f, indent=1)
print(json.dumps(out.get('user'), indent=1))
for r in out.get('repos', []):
    print(f"  {r['name']:38s} {r['language']!s:14s} pushed {r['pushed_at']} stars {r['stars']} fork {r['fork']}")
    print(f"      {r['description']}")
    print(f"      {r['html_url']}")