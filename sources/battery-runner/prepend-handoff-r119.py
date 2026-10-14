"""prepend-handoff-r119.py — prepend the r119 block to HANDOFF.md.

The registered r109 form: anchor = the LIVE (top) handoff heading's LAST
content line (the line ABOVE the first blank separator after the heading
block); insert the new block ABOVE it; idempotence-gated on the run-119
token; the sentinel lines (build markers) stripped. D79 applied: the
needle = the r118 heading's LAST line EDGE-TO-EDGE (through the newline).
"""
import hashlib, sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = b'research cron run 119'
NEW = open('/Users/curtisfox/.hermes/cache/scratch/r119-handoff-block.md',
           'rb').read()

data = open(H, 'rb').read()
if TOKEN in data[:4000]:
    print("ABORT: run-119 token already in HANDOFF head.")
    sys.exit(1)

# the live top heading = the r118 block's FIRST line
needle118h = b'# 2026-10-15, research cron run 118 (~03:2x-04:1x AEDT)'
if data.count(needle118h) != 1:
    print("ABORT: the live r118 handoff heading is not unique/absent.")
    sys.exit(1)

# D79 form: the needle = the r118 heading's FIRST line edge-to-edge —
# the em-dash is IN the line (U+2014); the byte form confirmed by the
# in-run probe (diag-handoff-needle-r119.py).
needle = (b'# 2026-10-15, research cron run 118 (~03:2x-04:1x AEDT)'
          b' \xe2\x80\x94 THE O-FACE\n')
assert data.count(needle) == 1
pos = data.find(needle)
ins = NEW.rstrip(b'\n') + b'\n'
new = data[:pos] + ins + data[pos:]
assert new[pos + len(ins):] == data[pos:]
open(H, 'wb').write(new)
print("HANDOFF:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])