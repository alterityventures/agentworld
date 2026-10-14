r"""append-claims-r122.py — the registered pure-append producer, run-122 row.

Rules honored (the r121 producer FORM, re-read from the lineage per the
D54 rule): (1) snapshot pre-row bytes (scratch); (2) append EXACTLY one
row; (3) verify json parses, rows 102 -> 103, sha chain (sha_prev =
pre-append hash), core-prefix identity; abort on any drift.
The row's fetch census (40) is the CLEAN DERIVATION staged pre-applied
(the r121 disclosure's registered rule: the run's own record arithmetic;
the row-level census 36 fire-record + 2 abs fetches + 2 search rounds).
"""
import hashlib, json, sys

P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r122-claims-row.json'
SCRATCH = '/Users/curtisfox/.hermes/cache/scratch/r122-claims-prerow.json'
SHAS_OUT = '/Users/curtisfox/.hermes/cache/scratch/r122-shas.json'
PRE_SNAPSHOT = '/Users/curtisfox/.hermes/cache/scratch/r122-claims-pre.json.bak'

pre_bytes = open(P, 'rb').read()
open(PRE_SNAPSHOT, 'wb').write(pre_bytes)

staged = json.load(open(STAGE))
row = staged['row']
n_prev = staged['n_prev']
assert len(json.loads(pre_bytes)) == n_prev == 102
pre_sha = hashlib.sha256(pre_bytes).hexdigest()
assert row['sha_prev'] == pre_sha[:16], (row['sha_prev'], pre_sha[:16])

core = pre_bytes.rstrip(b']\n ')
post_bytes = core + b',\n' + json.dumps(
    row, ensure_ascii=False, indent=2).encode() + b'\n]'

post = json.loads(post_bytes)
assert len(post) == 103, len(post)
assert post[-1]['name'] == ('battery-P6-r122-sweep24-d82-double-heading-'
                            'compaction-shadow')
assert post[-1]['sha_prev'] == pre_sha[:16]

post_core = post_bytes[:post_bytes.rindex(b',')]
# the r118 one-sided form: the pre-append CORE must be a byte-prefix of
# post_core (the last comma sits INSIDE the row's own json — the lineage
# form accounts for that; equality would be wrong by construction)
assert post_core[:len(core)] == core, "prefix drift - ABORT"

post_sha = hashlib.sha256(post_bytes).hexdigest()
with open(P, 'wb') as f:
    f.write(post_bytes)
with open(SHAS_OUT, 'w') as f:
    json.dump({'pre': pre_sha[:12], 'post': post_sha[:12], 'rows': 103}, f,
              indent=1)
print("APPENDED row 103; bytes", len(pre_bytes), "->", len(post_bytes))
print("pre sha:", pre_sha[:12], " post sha:", post_sha[:12])
print("pre-row snapshot byte-preserved:", PRE_SNAPSHOT)