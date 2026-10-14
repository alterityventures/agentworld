"""repair-r118-anchor.py — the D69-class repair, disclosed in-run.

The r118 appender's first execution anchored at the r117 heading's LINE-2
needle instead of the heading's LAST line: the r118 entry block sits BETWEEN
the r117 heading's first two lines ("# 2026-10-15, research cron run 117 "
"(~01:4x-02:5x AEDT) — THE" and the now-duplicated "# BUS-SOURCE MECHANISM
READ (the harness lane's desk leg: the uab repo" line). The r117 heading is
SPLIT. This repair removes the r118 block bytes from their wrong place and
re-inserts them ABOVE the r117 heading's FIRST line, byte-exact.
"""
H = '/Users/curtisfox/agentworld/NOTES.md'
with open(H, 'rb') as f:
    data = f.read()

entry_start = data.find(b'# 2026-10-15, research cron run 118')
entry_end_marker = b'(see the entry\'s own block for the session record; the run\'s headline\nfinds and the bet ledger live below the fold of this heading block.)\n'
e_end = data.find(entry_end_marker)
assert entry_start != -1 and e_end != -1, "r118 block bytes not found"
e_end += len(entry_end_marker)
entry_bytes = data[entry_start:e_end]
# The block must end immediately before the split r117 heading's line-2:
after = data[e_end:]
assert after.startswith(b'\n# BUS-SOURCE MECHANISM READ (the harness lane\'s desk leg: the uab repo\n'), repr(after[:80])

head117_first = '# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n'.encode()
split_line2 = b'# BUS-SOURCE MECHANISM READ (the harness lane\'s desk leg: the uab repo\n'

# Reassemble: [prefix] + entry + \n + [full r117 heading block without the
# duplicated structure] — i.e. remove entry from its current position, then
# insert it above the r117 FIRST heading line.
before = data[:entry_start]
after_wrong = data[e_end:]          # starts with \n + split line-2 + rest of r117 block
# after_wrong currently = "\n" + line2 + rest-of-r117... — where line2 was
# ORIGINALLY part of the r117 heading. Restore = before + after_wrong (r117
# whole), then insert entry before "before"'s occurrence of head117_first.
r117_pos = before.rfind(head117_first)
assert r117_pos != -1
restored = before[:r117_pos] + before[r117_pos:]  # no-op on bytes
whole = before + after_wrong
# sanity: the split is gone
assert whole.count(split_line2) == 1, whole.count(split_line2)
assert head117_first in whole
# now insert entry above the r117 heading
p2 = whole.rfind(head117_first)
fixed = whole[:p2] + entry_bytes + b'\n' + whole[p2:]
open(H, 'wb').write(fixed)
import hashlib
print("repaired; NOTES bytes:", len(fixed), "sha:", hashlib.sha256(fixed).hexdigest()[:12])