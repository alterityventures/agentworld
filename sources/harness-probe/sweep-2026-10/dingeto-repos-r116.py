import urllib.request, json, os

# Fetch the two most code-relevant Dingeto repos' READMEs + trees:
#   monitorable-belief-state (pushed 2026-08-19 — paper submitted 2026-07-21/22,
#     so it is the right vintage) and training-time-interpretability.
base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/',
base = base[0]
os.makedirs(base, exist_ok=True)
out = {}

def get_text(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8', errors='replace')

def get_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

for repo in ['monitorable-belief-state', 'fmap-alignment-probing', 'open-r-lens']:
    try:
        readme = get_text(f'https://raw.githubusercontent.com/hiskuDN/{repo}/main/README.md')
        with open(base + f'r116-dingeto-{repo}-readme.md', 'w') as f:
            f.write(readme)
        try:
            tree = get_json(f'https://api.github.com/repos/hiskuDN/{repo}/git/trees/main?recursive=1')
            paths = [t['path'] for t in tree.get('tree', [])]
            with open(base + f'r116-dingeto-{repo}-tree.json', 'w') as f:
                json.dump(paths, f, indent=1)
            out[repo] = {'readme_chars': len(readme), 'n_tree_paths': len(paths)}
        except Exception as e:
            out[repo] = {'readme_chars': len(readme), 'tree_error': str(e)}
    except Exception as e:
        out[repo] = f"README ERROR: {e}"

print(json.dumps(out, indent=1))