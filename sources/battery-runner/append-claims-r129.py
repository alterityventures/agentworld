"""append-claims-r129.py — the registered pure-append producer, run-129
row (sweep-31 landing + the persona-bayes chase).

Rules honored (the r128 producer FORM, re-read from the lineage per the
D54 rule): (1) snapshot pre-row bytes (scratch); (2) append EXACTLY one
row; (3) verify json parses, rows 109 -> 110, sha chain (sha_prev =
pre-append hash), core-prefix identity; abort on any drift."""
import hashlib, json, sys

P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r129-claims-row.json'
SHAS_OUT = '/Users/curtisfox/.hermes/cache/scratch/r129-shas.json'
PRE_SNAPSHOT = '/Users/curtisfox/.hermes/cache/scratch/r129-claims-pre.json.bak'

pre_bytes = open(P, 'rb').read()
open(PRE_SNAPSHOT, 'wb').write(pre_bytes)

staged = json.load(open(STAGE))
row = staged['row']
n_prev = staged['n_prev']
assert len(json.loads(pre_bytes)) == n_prev == 109
pre_sha = hashlib.sha256(pre_bytes).hexdigest()
assert row['sha_prev'] == pre_sha[:16], (row['sha_prev'], pre_sha[:16])

core = pre_bytes.rstrip(b']\n ')
post_bytes = core + b',\n' + json.dumps(
    row, ensure_ascii=False, indent=2).encode() + b'\n]'

post = json.loads(post_bytes)
assert len(post) == 110, len(post)
assert post[-1]['name'] == 'battery-P6-r129-sweep31-persona-bayes-chase'
assert post[-1]['sha_prev'] == pre_sha[:16]

post_core = post_bytes[:post_bytes.rindex(b',')]
assert post_core[:len(core)] == core, "prefix drift - ABORT"

post_sha = hashlib.sha256(post_bytes).hexdigest()
with open(P, 'wb') as f:
    f.write(post_bytes)
with open(SHAS_OUT, 'w') as f:
    json.dump({'pre': pre_sha[:12], 'post': post_sha[:12], 'rows': 110},
              f, indent=1)
print("APPENDED row 110; bytes", len(pre_bytes), "->", len(post_bytes))
print("pre sha:", pre_sha[:12], " post sha:", post_sha[:12])
print("pre-row snapshot byte-preserved:", PRE_SNAPSHOT)