import json, urllib.request, sys

urls = {
    'uab/data.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/uab/data.py',
    'uab/corpus.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/uab/corpus.py',
    'uab/onboard.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/uab/onboard.py',
    'scripts/02_extract_activations.py': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/scripts/02_extract_activations.py',
    'configs/default.yaml': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/configs/default.yaml',
    'README.md': 'https://raw.githubusercontent.com/suhyeon0123/Universal_Activation_Bus/main/README.md',
}
base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
out = {}
for name, url in urls.items():
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            content = r.read().decode('utf-8', errors='replace')
        safe = name.replace('/', '_')
        with open(base + 'uab-src-' + safe, 'w') as f:
            f.write(content)
        out[name] = len(content)
    except Exception as e:
        out[name] = f"ERROR: {e}"
print(json.dumps(out, indent=1))