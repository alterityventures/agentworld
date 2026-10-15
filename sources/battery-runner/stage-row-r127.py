"""stage-row-r127.py — re-stage the claims row with the LIVE pre-sha (the
row json was drafted first; this stage pass reads the live CLAIMS.json,
computes sha_prev, patches the staged row, and re-verifies the full
append arithmetic before the appender runs)."""
import hashlib, json

CLAIMS = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r127-claims-row.json'

blob = open(CLAIMS, 'rb').read()
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
print('rows_prev:', len(rows), 'pre_sha:', pre)

staged = json.load(open(STAGE))
if 'row' in staged:
    row = staged['row']
else:
    row = staged          # the draft stage file IS the row
for k, v in (('headline', 2900), ('claims', 8)):
    if len(row[k]) > v:
        print('WARN', k, 'len', len(row[k]), '> max', v)
assert len(row['headline']) <= 2900, 'headline over lineage length (D88 gate)'
assert all(len(c) <= 950 for c in row['claims']), 'claims item over length'
row['sha_prev'] = pre
json.dump({'row': row, 'n_prev': len(rows), 'pre_sha': pre},
          open(STAGE, 'w'), indent=1)
print('staged with sha_prev', pre, 'rows_prev', len(rows))
print('name:', row['name'])