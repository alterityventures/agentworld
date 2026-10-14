import hashlib

H = '/Users/curtisfox/agentworld/NOTES.md'
with open(H, 'rb') as f:
    data = f.read()

# remove the stray blank line between the r118 block's tail and the r117 heading
seg = b'finds and the bet ledger live below the fold of this heading block.)\n\n# 2026-10-15, research cron run 117'
count = data.count(seg)
assert count == 1, count
rep = b'finds and the bet ledger live below the fold of this heading block.)\n# 2026-10-15, research cron run 117'
fixed = data.replace(seg, rep)
open(H, 'wb').write(fixed)
print("blank line dropped:", len(data), "->", len(fixed), "sha", hashlib.sha256(fixed).hexdigest()[:12])