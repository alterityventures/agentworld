#!/opt/homebrew/bin/python3.14
"""Run 58: probe Macar repo tree (does the code really exist)."""
import json
d = json.load(open('/Users/curtisfox/agentworld/sources/will-thread/macar-repo-tree.json'))
print('tree keys:', list(d.keys()))
if 'tree' in d:
    t = d['tree']
    print('entries:', len(t))
    # top-level
    top = [e for e in t if '/' not in e['path']]
    print('top-level entries:', [e['path'] for e in top])
    # count by extension
    from collections import Counter
    c = Counter(e['path'].split('.')[-1] for e in t if '.' in e['path'])
    print('ext counts:', c.most_common(12))
    # look for the key deliverables: concept list, bias vector, prompts
    keys = [e['path'] for e in t if any(k in e['path'].lower() for k in
            ['concept', 'prompt', 'bias', 'judge', 'vector', 'readme'])]
    print('key files (first 25):')
    for k in keys[:25]:
        print('  ', k)