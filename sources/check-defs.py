import json, os
BASE = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main')
data = BASE + '/bot/consensus-data'
defs = BASE + '/definitions'
slugs = sorted(json.load(open(os.path.join(data, f)))['slug'] for f in os.listdir(data) if f.endswith('.json'))
for s in slugs:
    p = os.path.join(defs, s + '.md')
    first = '(no definition file)'
    if os.path.exists(p):
        lines = [l.rstrip() for l in open(p)]
        # first non-header, non-annotation paragraph line after '## Definition'
        try:
            i = lines.index('## Definition')
            first = next(l for l in lines[i+1:] if l and not l.startswith('*'))
        except (ValueError, StopIteration):
            first = next((l for l in lines if l and not l.startswith('#') and not l.startswith('*')), first)
    print(f"{s:44s} | {first[:150]}")