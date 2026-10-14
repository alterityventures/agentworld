import json

# The HF papers page is a SvelteKit SPA; the data is in a __data.json endpoint.
import urllib.request

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
urls = [
    'https://huggingface.co/papers/2607.20379/__data.json',
    'https://www.hiskiasdingeto.com/',
]
out = {}
for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            content = r.read().decode('utf-8', errors='replace')
        with open(base + ('r116-dingeto-hf-data.json' if '__data' in url else 'r116-dingeto-site-home.html'), 'w') as f:
            f.write(content)
        out[url] = len(content)
    except Exception as e:
        out[url] = f"ERROR: {e}"
print(json.dumps(out, indent=1))