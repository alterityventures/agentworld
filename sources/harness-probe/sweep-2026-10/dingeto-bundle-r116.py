import urllib.request, re, json

# The SPA's JS bundle will carry the publications + any code links
base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
url = 'https://www.hiskiasdingeto.com/assets/index-VKc7bEbm.js'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=30) as r:
    js = r.read().decode('utf-8', errors='replace')
with open(base + 'r116-dingeto-site-bundle.js', 'w') as f:
    f.write(js)
print("JS BUNDLE:", len(js))

# hunt: github links, 'StackOne', email, affiliations
for pat in [r'github\.com/[\w\-./]+', r'StackOne[\w]*', r'[\w.]+@[\w.\-]+', r'Google|DeepMind|Anthropic|OpenAI|Redwood|METR|Apollo']:
    hits = re.findall(pat, js)[:15]
    print(f"\n== {pat}: {len(hits)}")
    for h in set(hits):
        print("   ", h)

# publications array: find the section mentioning 2607.20379
i = js.find('2607.20379')
if i > 0:
    print("\nARXIV-ID CONTEXT:", js[max(0, i-600):i+600])
else:
    print("\nNO arxiv id in bundle")