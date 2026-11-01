import os, re, json

def search_file(path, patterns):
    hits = []
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        for i, line in enumerate(lines, 1):
            for p_name, pat in patterns.items():
                if pat.search(line):
                    hits.append((i, p_name, line.strip()[:200]))
    except Exception as e:
        pass
    return hits

patterns = {
    'anticanary': re.compile(r'anti[-_]?canary', re.I),
    'dual_use': re.compile(r'dual[-_\s]use', re.I),
    'precis': re.compile(r'pr[eé]cis', re.I),
    'canary': re.compile(r'canary', re.I),
}

results = {}
# Check THE-DAY-2026-10-22-23-transcript.md specifically
t_path = '/Users/curtisfox/agentworld/THE-DAY-2026-10-22-23-transcript.md'
results[t_path] = search_file(t_path, patterns)

# Walk agentworld, shrike (excluding Store-V2 except .hermes/skills), umbra
for root_dir in ['/Users/curtisfox/agentworld', '/Users/curtisfox/shrike', '/Users/curtisfox/umbra', '/Users/curtisfox/shrike/Store-V2/agent-quarantine-20261024/dot_hermes_20261023_184603/skills']:
    for root, dirs, files in os.walk(root_dir):
        if 'Store-V2' in root and 'dot_hermes_20261023_184603/skills' not in root:
            continue
        if '.git' in dirs:
            dirs.remove('.git')
        for fn in files:
            if fn.endswith(('.md', '.txt', '.json', '.py', '.sh', '.tex', '.yaml', '.yml')):
                fp = os.path.join(root, fn)
                if fp == t_path:
                    continue
                h = search_file(fp, patterns)
                if h:
                    results[fp] = h[:30]

out_path = '/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/canary_precis_hits.json'
with open(out_path, 'w') as f:
    json.dump(results, f, indent=2)
print(f"Wrote {len(results)} files with hits to {out_path}")
for fp, h in sorted(results.items()):
    print(f"{fp}: {len(h)} hits")
