r"""prepend-handoff-r118.py — the registered prepender form (D76 substring
strip), authoring run 118. Prepends the r118 handoff block to HANDOFF.md.
The marker line carries the sentinel OUTSIDE its substring-strip window:
the strip is SUBSTRING-wise (the D76 lesson), so the sentinel must not ride
the block's first heading line.
"""
import hashlib

H = '/Users/curtisfox/agentworld/HANDOFF.md'
p = '/Users/curtisfox/.hermes/cache/scratch/r118-handoff-block.md'

block = open(p, 'rb').read()
assert b'RUN-118-PREPEND-DONE' not in block, "sentinel inside block — ABORT"
assert b'<!-- PREPENDED r118 -->' not in block

with open(H, 'rb') as f:
    data = f.read()

new = block + data
open(H, 'wb').write(new)
print("HANDOFF:", len(data), "->", len(new), "sha", hashlib.sha256(new).hexdigest()[:12])