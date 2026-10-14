"""probe-entry-shape2.py — no D79 line found in the entry's first 2500 bytes;
scan the WHOLE entry for D79."""
d = open('/Users/curtisfox/agentworld/NOTES.md','rb').read()
i = d.find(b'# 2026-10-15, research cron run 118')
j = d.find(b'THE POWER LINE', i)
seg = d[i:j+400]
lines = seg.split(b'\n')
n = 0
for k, ln in enumerate(lines):
    if b'D79' in ln:
        n += 1
        print("LINE", k, ":", ln[:180])
print("D79 lines in entry:", n)
# the entry's own D79 section header hunt
k = seg.find(b'## D79')
print("'## D79' present:", k != -1)
if k != -1:
    print(seg[k:k+300].decode('utf-8', 'replace'))