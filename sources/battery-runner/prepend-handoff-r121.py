"""prepend-handoff-r121.py — prepend the r121 block to HANDOFF.md.

The registered r109 form: anchor = the LIVE (top) handoff heading's FIRST
line edge-to-edge (the D79-COMPLETE form); insert the new block ABOVE it;
idempotence-gated on the run-121 token; the sentinel lines (build markers)
stripped; explicit byte-form of the needle (the em-dash U+2014 verified
against the live file's head).
"""
import hashlib, sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = b'research cron run 121'
NEW = open('/Users/curtisfox/.hermes/cache/scratch/r121-handoff-block.md',
           'rb').read()

data = open(H, 'rb').read()
if TOKEN in data[:4000]:
    print("ABORT: run-121 token already in HANDOFF head.")
    sys.exit(1)

# the live top heading = the r120 block's FIRST line (edge-to-edge; the
# em-dash is IN the line, U+2014 — byte form verified against the live file)
needle = (b'# 2026-10-15, research cron run 120 (~06:5x-08:0x AEDT)'
          b' \xe2\x80\x94 SWEEP-22 + THE\n')
if data.count(needle) != 1:
    print(f"ABORT: the live r120 handoff heading is not unique/absent "
          f"(count={data.count(needle)}).")
    sys.exit(1)

pos = data.find(needle)
ins = NEW.rstrip(b'\n') + b'\n'
new = data[:pos] + ins + data[pos:]
assert new[pos + len(ins):] == data[pos:]
open(H, 'wb').write(new)
print("HANDOFF:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])