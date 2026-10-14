import urllib.request, json, time

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

# 1. The three candidate users' repo lists (need the /users endpoint for public_repos)
out = {}
for login in ['Merihun', 'GirmaDingeto', 'dingetom']:
    try:
        u = get(f'https://api.github.com/users/{login}')
        repos = get(f'https://api.github.com/users/{login}/repos?per_page=100&sort=updated')
        out[login] = {
            'id': u.get('id'),
            'created_at': u.get('created_at'),
            'public_repos': u.get('public_repos'),
            'bio': u.get('bio'),
            'location': u.get('location'),
            'repos': [{
                'name': r.get('name'),
                'created_at': r.get('created_at'),
                'pushed_at': r.get('pushed_at'),
                'description': r.get('description'),
                'language': r.get('language'),
                'fork': r.get('fork'),
                'html_url': r.get('html_url'),
            } for r in repos],
        }
    except Exception as e:
        out[login] = f"ERROR: {e}"
    time.sleep(1)

with open('/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/gh-dingeto-users-r116.json', 'w') as f:
    json.dump(out, f, indent=1)

for login, data in out.items():
    print(f"== {login}")
    if isinstance(data, str):
        print("  ", data); continue
    print(f"   created {data['created_at']} repos {data['public_repos']} bio {data['bio']}")
    for r in data['repos'][:15]:
        print(f"   {r['name']:30s} {r['language']!s:12s} pushed {r['pushed_at']}  {r['html_url']}")