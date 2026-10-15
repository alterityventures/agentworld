#!/usr/bin/env python3
"""prepend-handoff-r131.py — the registered top form: prepend the r131
handoff block to HANDOFF.md (idempotence-gated on the run-131 token;
tail byte-frozen)."""
import hashlib
import sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = b'research cron run 131'
BLOCK = '/Users/curtisfox/.hermes/cache/scratch/r131-handoff-block.md'

data = open(H, 'rb').read()
if TOKEN in data:
    print('ABORT: run-131 token already in HANDOFF.')
    sys.exit(1)

# the prior block (r130) must be present exactly once and stay byte-frozen
needle130 = b'# 2026-10-16, research cron run 130'
assert data.count(needle130) == 1, 'r130 handoff anchor drift'
pos130 = data.find(needle130)
assert pos130 == 0, 'HANDOFF top is not the r130 block'

block = open(BLOCK, 'rb').read()
assert block.startswith(b'# 2026-10-16, research cron run 131')
new = block + b'\n' + data
assert new[len(block) + 1:] == data
open(H, 'wb').write(new)
print('HANDOFF.md:', len(data), '->', len(new), 'bytes',
      'sha', hashlib.sha256(new).hexdigest()[:12])