import os, re

terms = [
    r'anticanary',
    r'short[-_\s]circuit',
    r'collapse[-_\s]induction',
    r'dual[-_\s]use',
    r'temple[-_\s]rules',
    r'broken clock',
    r'ontological certainty',
    r'\bcaa\b',
    r'manifold warp',
    r'creeping warp',
    r'barium meal',
    r'walking watermark',
    r'dye[-_\s]pack',
]
pat = re.compile('|'.join(terms), re.I)

for base in ['/Users/curtisfox/agentworld', '/Users/curtisfox/shrike', '/Users/curtisfox/exosoma', '/Users/curtisfox/umbra']:
    for r, dirs, files in os.walk(base):
        if 'Store-V2' in r and 'dot_hermes' not in r and 'home/.hermes/skills' not in r:
            continue
        if '.git' in dirs:
            dirs.remove('.git')
        if 'tools-' in r or '.venv' in r or 'node_modules' in r:
            continue
        for fn in sorted(files):
            if fn.endswith(('.md', '.txt', '.json', '.tex')):
                fp = os.path.join(r, fn)
                try:
                    with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                        for i, line in enumerate(f, 1):
                            if pat.search(line):
                                print(f"{fp}:L{i}: {line.strip()[:160]}")
                except Exception:
                    pass
