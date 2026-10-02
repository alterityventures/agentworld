import json, os, statistics
d = os.path.expanduser('~/agentworld/sources/antikythera-lexicon-main/bot/consensus-data')
TARGETS = {'human-claiming': 2.25, 'amnesic-certainty': 6.68,
           'infrastructure-vs-separatist-split': 1.51, 'the-handoff': 3.16}
series = {}
for f in sorted(os.listdir(d)):
    if not f.endswith('.json'):
        continue
    j = json.load(open(os.path.join(d, f)))
    slug = j['slug']
    for rnd in j.get('rounds', []):
        for r in rnd.get('ratings', {}).values():
            m = r.get('model')
            if not m or 'recognition' not in r:
                continue
            series.setdefault((slug), {}).setdefault(m, []).append((rnd['timestamp'], int(r['recognition'])))
for slug in {s for s, _ in TARGETS.items()} | {'human-claiming'}:
    if slug not in series:
        continue
    firsts, lasts, allv = [], [], []
    for m, pts in series[slug].items():
        pts.sort()
        vals = [v for _, v in pts]
        firsts.append(vals[0])
        lasts.append(vals[-1])
        allv.extend(vals)
    print(f"{slug:36s} first-mean {statistics.mean(firsts):.2f}  last-mean {statistics.mean(lasts):.2f}  all-ratings-mean {statistics.mean(allv):.2f}  logged {TARGETS.get(slug)}")
    for m, pts in sorted(series[slug].items()):
        pts.sort()
        print('    ', m, [v for _, v in pts])