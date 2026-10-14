"""probe-entry-shape.py — the entry IS in (heading + POWER LINE + census line),
but the D79-paragraph token form differs from the lint's needle. Print the
D79 paragraph's head to get its exact bytes."""
d = open('/Users/curtisfox/agentworld/NOTES.md','rb').read()
i = d.find(b'# 2026-10-15, research cron run 118')
j = d.find(b'THE POWER LINE', i)
print("entry span:", i, j)
seg = d[i:i+2500]
# print the D79 lines
import re
lines = seg.split(b'\n')
for ln in lines:
    if b'D79' in ln:
        print("LINE:", ln[:160])