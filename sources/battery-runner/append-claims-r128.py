"""append-claims-r128.py — the registered pure-append producer, run-128
row (sweep-30 landing + the assistant-axis full renders).

Rules honored (the r127 producer FORM, re-read from the lineage per the
D54 rule): (1) snapshot pre-row bytes (scratch); (2) append EXACTLY one
row; (3) verify json parses, rows 108 -> 109, sha chain (sha_prev =
pre-append hash), core-prefix identity; abort on any drift.
The row's fetch census is the DECLARED DERIVATION staged pre-applied
(4: 2 the fork watch + 2 the arXiv full renders, all captures
committed)."""
import hashlib, json, sys

P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r128-claims-row.json'
SHAS_OUT = '/Users/curtisfox/.hermes/cache/scratch/r128-shas.json'
PRE_SNAPSHOT = '/Users/curtisfox/.hermes/cache/scratch/r128-claims-pre.json.bak'

pre_bytes = open(P, 'rb').read()
open(PRE_SNAPSHOT, 'wb').write(pre_bytes)

staged = json.load(open(STAGE))
row = staged['row']
n_prev = staged['n_prev']
assert len(json.loads(pre_bytes)) == n_prev == 108
pre_sha = hashlib.sha256(pre_bytes).hexdigest()
assert row['sha_prev'] == pre_sha[:16], (row['sha_prev'], pre_sha[:16])

core = pre_bytes.rstrip(b']\n ')
post_bytes = core + b',\n' + json.dumps(
    row, ensure_ascii=False, indent=2).encode() + b'\n]'

post = json.loads(post_bytes)
assert len(post) == 109, len(post)
assert post[-1]['name'] == 'battery-P6-r128-sweep30-assistant-axis-full-renders'
assert post[-1]['sha_prev'] == pre_sha[:16]

post_core = post_bytes[:post_bytes.rindex(b',')]
assert post_core[:len(core)] == core, "prefix drift - ABORT"

post_sha = hashlib.sha256(post_bytes).hexdigest()
with open(P, 'wb') as f:
    f.write(post_bytes)
with open(SHAS_OUT, 'w') as f:
    json.dump({'pre': pre_sha[:12], 'post': post_sha[:12], 'rows': 109},
              f, indent=1)
print("APPENDED row 109; bytes", len(pre_bytes), "->", len(post_bytes))
print("pre sha:", pre_sha[:12], " post sha:", post_sha[:12])
print("pre-row snapshot byte-preserved:", PRE_SNAPSHOT)