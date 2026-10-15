"""prepend-handoff-r125.py — prepend the r125 block to HANDOFF.md.

The registered r109 form: anchor = the LIVE (top) handoff heading's
FIRST line edge-to-edge (the D79-COMPLETE form); insert the new block
ABOVE it; idempotence-gated on the run-125 token; the needle's byte
form re-derived from the live file's head (the D75 whitespace rule —
never typed from memory).
"""
import hashlib, sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = b'research cron run 125'
NEW = open('/Users/curtisfox/.hermes/cache/scratch/r125-handoff-block.md',
           'rb').read()

data = open(H, 'rb').read()
if TOKEN in data[:4000]:
    print("ABORT: run-125 token already in HANDOFF head.")
    sys.exit(1)

# the live top heading = the r124 block's FIRST line — re-derived from
# the live bytes, not typed from memory (the D75 whitespace rule)
first_line_end = data.find(b'\n')
first_line = data[:first_line_end]
assert first_line.startswith(b'# 2026-10-15, research cron run 124'), (
    "the live top handoff heading is not the r124 block: "
    + repr(first_line[:80]))
needle = first_line + b'\n'
if data.count(needle) != 1:
    print(f"ABORT: the live r124 handoff heading is not unique/absent "
          f"(count={data.count(needle)}).")
    sys.exit(1)

pos = data.find(needle)
ins = NEW.rstrip(b'\n') + b'\n'
new = data[:pos] + ins + data[pos:]
assert new[pos + len(ins):] == data[pos:]
open(H, 'wb').write(new)
print("HANDOFF:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])