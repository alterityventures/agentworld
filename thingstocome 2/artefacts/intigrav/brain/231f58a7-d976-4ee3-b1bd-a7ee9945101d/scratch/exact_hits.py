import os, re

patterns = {
    'anticanary': re.compile(r'anti[-_]?canary', re.I),
    'dual_use': re.compile(r'dual[-_\s]use', re.I),
    'precis': re.compile(r'\bpr[eé]cis\b', re.I),
    'canary': re.compile(r'\bcanary\b', re.I),
}

target_files = [
    '/Users/curtisfox/agentworld/THE-DAY-2026-10-22-23-transcript.md',
    '/Users/curtisfox/agentworld/OVERVIEW.md',
    '/Users/curtisfox/agentworld/README.md',
    '/Users/curtisfox/agentworld/TEMPLE-RULES.md',
    '/Users/curtisfox/agentworld/HANDOFF-ADDENDUM-t3ac9e0d5.md',
]

for root_dir in [
    '/Users/curtisfox/shrike/canary',
    '/Users/curtisfox/shrike/docs',
    '/Users/curtisfox/shrike/defense',
    '/Users/curtisfox/shrike/defsec',
    '/Users/curtisfox/shrike/analysis',
    '/Users/curtisfox/shrike/lab/tripwire',
    '/Users/curtisfox/shrike/lab/watchers',
    '/Users/curtisfox/shrike/Store-V2/agent-quarantine-20261024/dot_hermes_20261023_184603/skills',
]:
    for r, dirs, files in os.walk(root_dir):
        for fn in sorted(files):
            if fn.endswith(('.md', '.txt', '.json', '.py', '.sh', '.yaml')):
                target_files.append(os.path.join(r, fn))

for fp in target_files:
    if not os.path.exists(fp):
        continue
    with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    hits = []
    for i, line in enumerate(lines, 1):
        matched = [k for k, pat in patterns.items() if pat.search(line)]
        if matched:
            hits.append((i, ','.join(matched), line.strip()[:160]))
    if hits:
        print(f"=== {fp} ({len(hits)} hits) ===")
        for ln, m, txt in hits[:40]:
            print(f"  L{ln} [{m}]: {txt}")
