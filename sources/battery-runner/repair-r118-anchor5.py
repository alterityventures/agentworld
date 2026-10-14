"""repair-r118-anchor5.py — the fifth repair: the r118 entry's own FENCE line
claims the post-append sha (a693a86ad7ee) and the WRONG final sha state —
print the live facts and patch the fence's post-sha line in-place
(the D79-family repair; disclosed)."""

d = open('/Users/curtisfox/agentworld/NOTES.md','rb').read()
i = d.find(b'# 2026-10-15, research cron run 118')
j = d.find(b'# 2026-10-15, research cron run 117', i)
entry = d[i:j]
# the entry's sha line
for ln in entry.split(b'\n'):
    if b'sha 27bc7eb1292f' in ln or b'a693a86ad7ee' in ln:
        print("SHA LINE:", ln.decode('utf-8','replace')[:220])
print("live NOTES sha:", hashlib := __import__('hashlib').sha256(d).hexdigest()[:12])