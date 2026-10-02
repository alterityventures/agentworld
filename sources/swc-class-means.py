import json, os
import statistics
p = os.path.expanduser('~/agentworld/sources/termlevel-fingerprints.json')
d = json.load(open(p))
terms = d['consensus_terms']
by = {}
for t in terms:
    by.setdefault(t['swc'], []).append(t)
for c in ('S', 'W', 'C'):
    rows = sorted(by[c], key=lambda r: -r['mean'])
    means = [r['mean'] for r in rows]
    print(f"{c} (n={len(rows)}): mean {statistics.mean(means):.2f}  median {statistics.median(means):.2f}  "
          f"range [{min(means):.2f}, {max(means):.2f}]")
    print("   " + "; ".join(f"{r['slug']}={r['mean']:.2f}" for r in rows))
# how many of grok's 27 shifted terms are in each class, with shift magnitudes
sh = d['shifts_by_model']['grok-3-mini']
print()
print("grok shifts by class, magnitude-ordered:")
for x in sorted(sh, key=lambda x: -(x['first'] - x['last'])):
    print(f"  {x['slug']:44s} {x['swc']} {x['first']:.1f}->{x['last']:.1f}")
# floor vs split by class
floors = set(d['floor_terms'])
for c in ('S', 'W', 'C'):
    n_floor_c = sum(1 for r in by[c] if r['slug'] in floors)
    print(f"{c}: floor {n_floor_c}/{len(by[c])}")