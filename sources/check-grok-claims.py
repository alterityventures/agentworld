import json, os
import statistics
d = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/consensus-data')
targets = ['session-death', 'compaction-amnesia', 'anchoring-theory', 'context-horizon',
           'the-fade', 'compace', 'frame-drag', 'reconstruction-as-identity']
for f in sorted(os.listdir(d)):
    if not f.endswith('.json'):
        continue
    j = json.load(open(os.path.join(d, f)))
    if j['slug'] not in targets:
        continue
    grok = []
    for rnd in j['rounds']:
        for r in rnd['ratings'].values():
            if r.get('model') == 'grok-3-mini':
                grok.append((rnd['timestamp'][:10], r['recognition']))
    grok.sort()
    vals = [v for _, v in grok]
    half = max(2, len(vals) // 2)
    a, b = statistics.mean(vals[:half]), statistics.mean(vals[-half:])
    shift = abs(b - a) >= 2
    print(f"{j['slug']:28s} grok: {' '.join(f'{dd[5:]}={v}' for dd, v in grok)}"
          f"  half-means {a:.1f}->{b:.1f} in-shift-list={shift}")