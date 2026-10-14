import urllib.request, json, time, os

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
out = {}

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

# A. Fork counts / watch counts on the two repos (stargazers_url + forks)
for repo in ['suhyeon0123/Universal_Activation_Bus']:
    try:
        d = get(f'https://api.github.com/repos/{repo}')
        out['bus-repo'] = {
            'full_name': d.get('full_name'),
            'stars': d.get('stargazers_count'),
            'forks': d.get('forks_count'),
            'watchers': d.get('subscribers_count'),
            'open_issues': d.get('open_issues_count'),
            'created_at': d.get('created_at'),
            'pushed_at': d.get('pushed_at'),
            'default_branch': d.get('default_branch'),
        }
    except Exception as e:
        out['bus-repo'] = f"ERROR: {e}"
    time.sleep(1)

# B. The Bus's fork network (who forked = downstream users; the adoption face)
try:
    forks = get('https://api.github.com/repos/suhyeon0123/Universal_Activation_Bus/forks?per_page=100')
    out['bus-forks'] = [{
        'full_name': f.get('full_name'),
        'created_at': f.get('created_at'),
        'pushed_at': f.get('pushed_at'),
    } for f in forks]
except Exception as e:
    out['bus-forks'] = f"ERROR: {e}"

# C. Code search for RECAP / decodability supervision implementations (needs auth usually; try unauthenticated)
try:
    d = get('https://api.github.com/search/repositories?q=decodability+supervision&per_page=10')
    out['decodability-repos'] = {'total_count': d.get('total_count'), 'items': [
        {'full_name': i.get('full_name'), 'created_at': i.get('created_at'),
         'description': i.get('description'), 'stars': i.get('stargazers_count')} for i in d.get('items', [])]}
except Exception as e:
    out['decodability-repos'] = f"ERROR: {e}"

try:
    d = get('https://api.github.com/search/repositories?q=%22recap%22+activation+probe&per_page=10')
    out['recap-repos'] = {'total_count': d.get('total_count'), 'items': [
        {'full_name': i.get('full_name'), 'created_at': i.get('created_at'),
         'description': i.get('description'), 'stars': i.get('stargazers_count')} for i in d.get('items', [])]}
except Exception as e:
    out['recap-repos'] = f"ERROR: {e}"

with open(base + 'gh-probe-r116.json', 'w') as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1)[:5000])