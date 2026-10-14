import urllib.request

# bus.py / eval.py / train.py were only seen via web_extract (not written to
# disk). Persist them now — the captures the lint requires.
urls = {
    'uab-src-uab_bus.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/uab/bus.py',
    'uab-src-uab_eval.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/uab/eval.py',
    'uab-src-uab_train.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/uab/train.py',
}
base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
for name, url in urls.items():
    req = urllib.request.Request(url, headers={'User-Agent': 'agentworld-research'})
    with urllib.request.urlopen(req, timeout=30) as r:
        content = r.read().decode('utf-8', errors='replace')
    with open(base + name, 'w') as f:
        f.write(content)
    print(name, len(content))