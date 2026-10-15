"""stage-row-r129.py — stage the claims row for run 129 (sweep-31 landing
+ the persona-bayes chase), with the sha_prev patched at run time.
Enforces the B88 length gate (headline <= 2900; each claim <= 950)."""
import hashlib
import json

CLAIMS = ('/Users/curtisfox/agentworld/sources/battery-runner/'
          'CLAIMS.json')
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r129-claims-row.json'

blob = open(CLAIMS, 'rb').read()
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
print('rows_prev:', len(rows), 'pre_sha:', pre)

staged = json.load(open(STAGE))
row = staged['row'] if 'row' in staged else staged
assert len(rows) == 109, f"expected 109 rows, got {len(rows)}"
for k, v in (('headline', 2900), ('claims', 950)):
    items = row[k] if isinstance(row[k], list) else [row[k]]
    for it in items:
        if len(it) > v:
            print('WARN', k, 'len', len(it), '> max', v)
assert len(row['headline']) <= 2900, 'headline over lineage length (B88)'
assert all(len(c) <= 950 for c in row['claims']), 'claims item over length'
row['sha_prev'] = pre
json.dump({'row': row, 'n_prev': len(rows), 'pre_sha': pre},
          open(STAGE, 'w'), indent=1)
print('staged with sha_prev', pre, 'rows_prev', len(rows))
print('name:', row['name'])