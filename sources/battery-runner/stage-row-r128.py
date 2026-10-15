"""stage-row-r128.py — stage the claims row for run 128 (sweep-30 landing +
the assistant-axis full renders), with the sha_prev patched at run time."""
import hashlib, json

CLAIMS = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r128-claims-row.json'

blob = open(CLAIMS, 'rb').read()
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
print('rows_prev:', len(rows), 'pre_sha:', pre)

staged = json.load(open(STAGE))
row = staged['row'] if 'row' in staged else staged
for k, v in (('headline', 2900), ('claims', 8)):
    if len(row[k]) > v:
        print('WARN', k, 'len', len(row[k]), '> max', v)
assert len(row['headline']) <= 2900, 'headline over lineage length (B88 gate)'
assert all(len(c) <= 950 for c in row['claims']), 'claims item over length'
row['sha_prev'] = pre
json.dump({'row': row, 'n_prev': len(rows), 'pre_sha': pre},
          open(STAGE, 'w'), indent=1)
print('staged with sha_prev', pre, 'rows_prev', len(rows))
print('name:', row['name'])