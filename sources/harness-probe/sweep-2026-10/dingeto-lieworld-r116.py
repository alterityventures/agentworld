import urllib.request, os

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
urls = {
    'r116-mbs-lieworld-readme.md': 'https://raw.githubusercontent.com/hiskuDN/monitorable-belief-state/main/experiments/lieworld/README.md',
    'r116-mbs-lieworld-scope.md': 'https://raw.githubusercontent.com/hiskuDN/monitorable-belief-state/main/experiments/lieworld/scope.md',
    'r116-mbs-research-overview.md': 'https://raw.githubusercontent.com/hiskuDN/monitorable-belief-state/main/docs/research-overview.md',
}
for name, url in urls.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research'})
        with urllib.request.urlopen(req, timeout=30) as r:
            content = r.read().decode('utf-8', errors='replace')
        with open(base + name, 'w') as f:
            f.write(content)
        print(name, len(content))
    except Exception as e:
        print(name, "ERROR:", e)