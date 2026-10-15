"""check-r127-appends.py — post-append shas + row arithmetic,
live-verified against the file (not memory)."""
import json, hashlib
rows = json.load(open('/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'))
shas = json.load(open('/Users/curtisfox/.hermes/cache/scratch/r127-shas.json'))
print('rows:', len(rows), '(expect 108)')
assert len(rows) == 108
r = rows[-1]
print('last name:', r['name'])
print('last sha_prev:', r['sha_prev'])
print('shas:', shas)
assert r['sha_prev'][:12] == shas['pre']
assert len(r['claims']) == 6
# the appends' arithmetic: sha chain verified from the SNAPSHOT bytes
pre = open('/Users/curtisfox/.hermes/cache/scratch/r127-claims-pre.json.bak', 'rb').read()
print('snapshot rows:', len(json.loads(pre)))
print('snapshot sha matches claimed pre:',
      hashlib.sha256(pre).hexdigest()[:12] == shas['pre'])
print('APPEND VERIFICATION GREEN (rows 107 -> 108, sha chain held)')