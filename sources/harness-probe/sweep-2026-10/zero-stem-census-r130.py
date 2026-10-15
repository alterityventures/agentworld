#!/usr/bin/env python3
"""zero-stem census, r130 form: run the registered stem scan over THIS run's
new prose + code captures (the Self-models deep read + the fg experiments)."""
import os, json

BASE = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10'
FILES = [
    'rho-record-DESIGN_rho_record_v1-r130.md',
    'rho-record-RESULTS_v1-r130.md',
    'rho-record-metadata-r130.md',
    'selfmodels-MASTER-r130.md',
    'abs-2605.25459-r130.html',
]
for n in sorted(os.listdir(os.path.join(BASE, 'fg'))):
    FILES.append('fg/' + n)

STEMS = ['provenance', 'session', 'compaction', 'quota', 'spend']
out = {}
total_hits = []
for f in FILES:
    p = os.path.join(BASE, f)
    if not os.path.exists(p):
        continue
    text = open(p, encoding='utf-8', errors='replace').read().lower()
    hits = {s: text.count(s) for s in STEMS if text.count(s)}
    if hits:
        out[f] = hits
        total_hits.append((f, hits))
print(json.dumps(out, indent=1))
print('total stem hits census:', sum(sum(h.values()) for _, h in total_hits))
with open(os.path.join(BASE, 'zero-stem-census-r130.json'), 'w') as fp:
    json.dump({'files': FILES, 'stem_hits': out}, fp, indent=1)