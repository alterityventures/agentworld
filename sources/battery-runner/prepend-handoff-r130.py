#!/usr/bin/env python3
"""prepend-handoff-r130.py — the registered top form: prepend the r130
handoff block to HANDOFF.md (idempotence-gated on the run-130 token;
tail byte-frozen)."""
import hashlib, sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = b'research cron run 130'
BLOCK = '/Users/curtisfox/.hermes/cache/scratch/r130-handoff-block.md'

data = open(H, 'rb').read()
if TOKEN in data:
    print('ABORT: run-130 token already in HANDOFF.')
    sys.exit(1)

# the prior block (r129) must be present exactly once and stay byte-frozen
needle129 = b'# 2026-10-15, research cron run 129'
assert data.count(needle129) == 1, 'r129 handoff anchor drift'
pos129 = data.find(needle129)
assert pos129 == 0, 'HANDOFF top is not the r129 block'

block = open(BLOCK, 'rb').read()
assert block.startswith(b'# 2026-10-16, research cron run 130')
new = block + b'\n' + data
assert new[len(block) + 1:] == data
open(H, 'wb').write(new)
print('HANDOFF.md:', len(data), '->', len(new), 'bytes',
      'sha', hashlib.sha256(new).hexdigest()[:12])