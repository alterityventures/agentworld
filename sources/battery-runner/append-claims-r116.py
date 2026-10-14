import json, hashlib, shutil, os

# The registered pure-append form (the r114/r115 appender protocol):
#  - snapshot the pre-row file byte-preserved (scratch)
#  - append exactly one row
#  - verify: json parses, 96 -> 97, sha chain (the previous row's
#    committed sha_prev of 81f0e2e3... rides in the new row),
#    everything else byte-identical (prefix compare)
P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
SCRATCH = '/Users/curtisfox/.hermes/cache/scratch/r116-claims-prerow.json'

with open(P, 'rb') as f:
    pre_bytes = f.read()
with open(SCRATCH, 'wb') as f:
    f.write(pre_bytes)
pre_sha = hashlib.sha256(pre_bytes).hexdigest()

pre = json.loads(pre_bytes)
assert len(pre) == 96, len(pre)

with open('/Users/curtisfox/.hermes/cache/scratch/r116-row.json') as f:
    row = json.load(f)

post_bytes = pre_bytes.rstrip(b']\n ') + b',\n ' + json.dumps(row, ensure_ascii=False, indent=2).encode() + b'\n]'
# ensure the format stays a bare JSON list (lint schema: bare-list OK)
post = json.loads(post_bytes)
assert len(post) == 97, len(post)
assert post[-1]['claim_id'] == 'battery-P6-r116-dingeto-release-probe-sweep19'
assert post[-1]['sha_prev'] == pre_sha[:16], (post[-1]['sha_prev'], pre_sha[:16])
# prefix-identity: everything up to the new row byte-identical
pre_prefix = pre_bytes.rstrip(b']\n ')
post_prefix = post_bytes[:post_bytes.rindex(b',')]
assert pre_prefix == post_prefix[:len(pre_prefix)], "prefix drift — ABORT"

# the sha-chain: the previous row (r115) carried sha_prev = bb604401 (12) per log
prev_sha_prev = pre[-1].get('sha_prev')
print("r115 row sha_prev:", prev_sha_prev)
print("pre sha (r111->... chain):", pre_sha[:12])
print("post len:", len(post_bytes), "bytes")

with open(P, 'wb') as f:
    f.write(post_bytes)
print("APPENDED row 97; bytes", len(pre_bytes), "->", len(post_bytes))
post_sha = hashlib.sha256(post_bytes).hexdigest()
print("post sha256 (12):", post_sha[:12])
with open('/Users/curtisfox/.hermes/cache/scratch/r116-shas.json', 'w') as f:
    json.dump({'pre': pre_sha[:12], 'post': post_sha[:12], 'r115_sha_prev_field': prev_sha_prev}, f)
print("sha pair -> scratch/r116-shas.json")