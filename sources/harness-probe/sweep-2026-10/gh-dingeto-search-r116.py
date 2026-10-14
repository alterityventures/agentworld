import urllib.request, json

queries = {
    'dingeto-code-search': 'https://api.github.com/search/repositories?q=dingeto&per_page=10',
    'dingeto-user-search': 'https://api.github.com/search/users?q=dingeto&per_page=10',
    'stackone-user': 'https://api.github.com/search/users?q=stackone&per_page=5',
}
out = {}
for name, url in queries.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research', 'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
        slim = {'total_count': data.get('total_count')}
        items = []
        for it in data.get('items', []):
            items.append({
                'login': it.get('login'),
                'id': it.get('id'),
                'type': it.get('type'),
                'created_at': it.get('created_at'),
                'public_repos': it.get('public_repos') if it.get('public_repos') is not None else None,
                'html_url': it.get('html_url'),
                'description': it.get('description'),
            })
        slim['items'] = items[:10]
        out[name] = slim
    except Exception as e:
        out[name] = f"ERROR: {e}"

with open('/Users/curtisfox/.hermes/cache/scratch/gh-dingeto-search.json', 'w') as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1)[:6000])