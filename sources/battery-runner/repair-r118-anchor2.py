"""repair-r118-anchor2.py — the repair's SECOND live defect (disclosed).

The first repair moved the r118 entry above the r117 heading but left a
STRAY BLANK LINE between the r117 heading's line 1 and line 2 (line 5443 of
the pre-repair file: the "\n" that had separated entry from split-line2 was
absorbed into the r117 block's interior). This repair removes exactly one
newline between the r117 heading's line 1 and its line 2 — restoring the
r117 heading block to its committed byte-form.

Target: "run 117 ... THE\n\n# BUS-SOURCE MECHANISM READ" -> "run 117 ... THE\n# BUS-SOURCE..."
"""
import hashlib

H = '/Users/curtisfox/agentworld/NOTES.md'
with open(H, 'rb') as f:
    data = f.read()

seg = '# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n\n# BUS-SOURCE MECHANISM READ'.encode()
count = data.count(seg)
assert count == 1, count
replacement = seg.replace('\u2014 THE\n\n# BUS-SOURCE'.encode(), '\u2014 THE\n# BUS-SOURCE'.encode())
fixed = data.replace(seg, replacement)
open(H, 'wb').write(fixed)
print("blank-line removed; bytes:", len(fixed), "sha:", hashlib.sha256(fixed).hexdigest()[:12])
print("length delta:", len(data) - len(fixed))