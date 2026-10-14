"""probe-entry-state.py — is the r118 prose entry actually IN NOTES.md, and
where did the 1973151-byte sha dcd8c57f7753 write go?"""
d = open('/Users/curtisfox/agentworld/NOTES.md','rb').read()
print("bytes:", len(d))
for tok in [b'D79 (OURS, the appender', b'# 2026-10-15, research cron run 118 (~03:2x-04:1x AEDT)', b'THE POWER LINE', b'A four-cell sign structure is a census']:
    print(tok[:40], "->", d.count(tok))
import hashlib
print("sha:", hashlib.sha256(d).hexdigest()[:12])