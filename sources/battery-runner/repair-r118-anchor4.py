import hashlib

H = '/Users/curtisfox/agentworld/NOTES.md'
with open(H, 'rb') as f:
    data = f.read()

# The r117 heading's interior should separate "(see the ... block.)" from the
# r117 heading with a BLANK line (the original log's formatting between blocks
# is a blank line, per every other entry boundary). Restore exactly one.
seg = b"finds and the bet ledger live below the fold of this heading block.)\n# 2026-10-15, research cron run 117"
count = data.count(seg)
assert count == 1, count
rep = seg.replace(b"block.)\n#", b"block.)\n\n#")
fixed = data.replace(seg, rep)
open(H, 'wb').write(fixed)
print("blank line restored:", len(fixed), "sha", hashlib.sha256(fixed).hexdigest()[:12])
print("length delta:", len(fixed) - len(data))