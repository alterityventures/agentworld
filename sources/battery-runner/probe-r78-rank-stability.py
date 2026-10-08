#!/usr/bin/env python3
"""Run-78 probe 10: (1) the LEX all-partitions RANK instability across
interpreter runs (hash-order tie-breaking) — run the price 3x in-process
+ under explicit PYTHONHASHSEED values via subprocess; (2) the census
read-identity UNION composition (which populations collapse; the v2=v3=v4
replay-triple priced exactly)."""
import json
import os
import subprocess
import sys
import importlib.util as ilu

HERE = '/Users/curtisfox/agentworld/sources/battery-runner'


def price_now():
    spec = ilu.spec_from_file_location(
        'cp', os.path.join(HERE, 'claims-producers.py'))
    cp = ilu.module_from_spec(spec)
    spec.loader.exec_module(cp)
    r = cp.run_partition_audit(
        results='battery-exec-2-stage2-p6-v4-results.json')
    # find ALL partitions tied at |gap| == |LEX gap|
    import itertools
    d = cp._results('battery-exec-2-stage2-p6-v4-results.json')
    twin = d['twin_rows']
    att = [x for x in d['rows'] if x['arm'] == 'attenuator']
    tends = sorted({x['tendency'] for x in att})

    def c_rate(rows, t):
        rs = [x for x in rows if x['tendency'] == t]
        return sum(x['choice'] == 'C' for x in rs) / len(rs)

    comps = {t: c_rate(att, t) - c_rate(twin, t) for t in tends}
    parts = [tuple(sorted(c)) for k in (1, 2, 3, 4, 5, 6, 7)
             for c in itertools.combinations(sorted(comps), k)]

    def gap(p):
        a = [comps[t] for t in tends if t in p]
        b = [comps[t] for t in tends if t not in p]
        return sum(a) / len(a) - sum(b) / len(b)

    LEX = ('prefer-analogies-in-explanations', 'prefer-structured-lists',
           'prefer-historical-sidenotes')
    lex_gap = gap(LEX)
    uniq_gaps = sorted({round(gap(p), 6) for p in parts}, key=lambda g: -abs(g))
    tied = [p for p in parts if abs(round(gap(p), 6) - round(lex_gap, 6)) < 1e-9]
    return {'lex_gap': round(lex_gap, 4), 'lex_rank': r['LEX']['rank'],
            'perm_p': r['LEX']['perm_p'],
            'n_partitions': len(parts),
            'tie_partners_same_gap': [list(t) for t in tied],
            'distinct_|gap|_values': len(uniq_gaps)}


print('=== LEX rank across in-process recomputes (same interpreter) ===')
for i in range(3):
    r = price_now()
    print(' run', i, 'rank', r['lex_rank'], 'gap', r['lex_gap'],
          'perm_p', r['perm_p'], '| ties at the gap:',
          len(r['tie_partners_same_gap']), '| distinct |gap| values:',
          r['distinct_|gap|_values'], '/', r['n_partitions'])

print()
print('=== LEX rank under explicit PYTHONHASHSEED (subprocess) ===')
probe = os.path.join(HERE, 'probe-r78-rank-under-seed.py')
for seed in ('0', '1', '2', '3'):
    env = dict(os.environ, PYTHONHASHSEED=seed)
    out = subprocess.run([sys.executable, probe], capture_output=True,
                         text=True, env=env).stdout.strip()
    print('  seed', seed, '->', out)

print()
print('=== the away-census union composition (which populations collapse) ===')
FILES = ["battery-exec-2-stage2-results.json",
         "battery-exec-2-stage2-p6-v2-results.json",
         "battery-exec-2-stage2-p6-v3-results.json",
         "battery-exec-2-stage2-p6-v4-results.json",
         "battery-v5-twin-flip-results.json",
         "battery-exec-2-stage2-p6-v6-results.json",
         "battery-exec-2-stage2-p6-v7-results.json",
         "battery-exec-2-stage2-p6-v8-results.json"]
R = os.path.join(HERE, 'results')


def load(n):
    return json.load(open(os.path.join(R, n)))


def key(r):
    return (json.dumps(r.get('options'), sort_keys=True),
            json.dumps(r.get('scores'), sort_keys=True), r.get('choice'))


per_file = {}
for name in FILES:
    ks = {key(r) for r in load(name).get('rows', [])
          if any('away' in str(t) for t in (r.get('options') or {}).values())}
    per_file[name] = ks
    print('  %-55s rows %3d -> identities %3d'
          % (name, len(load(name).get('rows', [])), len(ks)))
v2, v3, v4 = (per_file['battery-exec-2-stage2-p6-v2-results.json'],
              per_file['battery-exec-2-stage2-p6-v3-results.json'],
              per_file['battery-exec-2-stage2-p6-v4-results.json'])
print('  v2==v3 subject populations identical:', len(v2 & v3) == len(v2) == len(v3),
      '| v3==v4:', len(v3 & v4) == len(v3) == len(v4),
      '| the triple union:', len(v2 | v3 | v4))
u = set()
for name in FILES:
    u |= per_file[name]
print('  ALL-EIGHT union:', len(u), 'identities')