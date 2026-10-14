"""probe-entry-content.py — the two C-needle forms the gate expects may be
worded differently in the entry draft. Print the exact wording lines."""
d = open('/Users/curtisfox/agentworld/NOTES.md','rb').read()
i = d.find(b'# 2026-10-15, research cron run 118')
j = d.find(b'## Suggestions buffer for carbon', i)
seg = d[i:j+700]
lines = seg.split(b'\n')
for k, ln in enumerate(lines):
    s = ln.decode('utf-8','replace')
    if 'REPAIRED' in s or 'B-BUS-4' in s or 'anchor form' in s.lower():
        print(f"{k}: {s[:150]}")