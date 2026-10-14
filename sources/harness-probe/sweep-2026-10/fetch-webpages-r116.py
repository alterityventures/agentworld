import urllib.request, json

pages = {
    'dingeto-hf-papers': 'https://huggingface.co/papers/2607.20379',
    'dingeto-personal-site': 'https://www.hiskiasdingeto.com/publications',
    'scholarfeed-bus': 'https://scholarfeed.org/paper/2608.09521',
}
out = {}
base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
for name, url in pages.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'})
        with urllib.request.urlopen(req, timeout=30) as r:
            content = r.read().decode('utf-8', errors='replace')
        with open(base + 'r116-' + name + '.html', 'w') as f:
            f.write(content)
        out[name] = len(content)
    except Exception as e:
        out[name] = f"ERROR: {e}"
print(json.dumps(out, indent=1))