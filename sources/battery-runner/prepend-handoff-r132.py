#!/usr/bin/env python3
"""prepend-handoff-r132.py — the registered top form: prepend the r132
handoff block to HANDOFF.md (idempotence-gated on the run-132 token;
tail byte-frozen)."""
import hashlib
import sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = b'research cron run 132'
BLOCK = '/Users/curtisfox/.hermes/cache/scratch/r132-handoff-block.md'

data = open(H, 'rb').read()
if TOKEN in data:
    print('ABORT: run-132 token already in HANDOFF.')
    sys.exit(1)

# the prior block (r131) must be present exactly once and stay byte-frozen
needle131 = b'# 2026-10-16, research cron run 131'
assert data.count(needle131) == 1, 'r131 handoff anchor drift'
pos131 = data.find(needle131)
assert pos131 == 0, 'HANDOFF top is not the r131 block'

block = open(BLOCK, 'rb').read()
assert block.startswith(b'# 2026-10-16, research cron run 132')
new = block + b'\n' + data
assert new[len(block) + 1:] == data
open(H, 'wb').write(new)
print('HANDOFF.md:', len(data), '->', len(new), 'bytes',
      'sha', hashlib.sha256(new).hexdigest()[:12])