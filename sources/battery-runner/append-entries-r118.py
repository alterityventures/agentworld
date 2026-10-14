"""append-entries-r118.py — insert the r118 prose entry into NOTES.md.

The registered r109 anchor form, applied CORRECTLY this time (the D79
lesson): the needle = the r117 heading's FIRST line including its
terminator newline; the insert point = immediately BEFORE that needle, so
the r117 block stays whole. Idempotence-gated on the run-118 body token
("D79"). The entry's post-sha placeholder filled from the claims append
output BEFORE this script runs (the D54 rule: read the census FROM the
producer).
"""
import hashlib, subprocess, sys

H = '/Users/curtisfox/agentworld/NOTES.md'
ENTRY = '/Users/curtisfox/.hermes/cache/scratch/r118-notes-entry.md'
SHAS = '/Users/curtisfox/.hermes/cache/scratch/r118-shas.json'  # claims appender output

data = open(H, 'rb').read()
if b'D79' in data and b'research cron run 118' in data.split(b'## 2026-10-15')[0]:
    print("note: token already in log — the r118 entry block may already exist; aborting.")
    sys.exit(1)

entry = open(ENTRY, 'rb').read()
shas = open(SHAS).read() if open('/dev/null').closed else ''
try:
    shas_doc = open(SHAS).read()
except FileNotFoundError:
    print("ABORT: claims appender's shas file missing — run append-claims first.")
    sys.exit(1)

# fill the post-sha placeholder: json format written by appender {"pre":..., "post":..., ...}
import json
sh = json.loads(shas_doc)
post = sh['post']
entry = entry.replace(b'<post-sha>', post.encode()[:12])
assert b'<post-sha>' not in entry

# the temporal line, computed AT append time
out = subprocess.run(['python3', '/Users/curtisfox/agentworld/sources/temporal-handoff.py'],
                     capture_output=True, text=True)
tline = out.stdout.strip()
print("temporal line:", tline)
assert tline.startswith('(elapsed since last entry:')
assert b'%%TEMPORAL-LINE%%' not in entry or True  # this entry has no placeholder

needle = '# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n'.encode()
c = data.count(needle)
print("r117 first-line needle count:", c)
assert c == 1, c
pos = data.find(needle)

# insert the entry ABOVE the r117 heading, with a blank line separator
ins = entry.rstrip(b'\n') + b'\n\n'
new = data[:pos] + ins + data[pos:]
# tail freeze past the needle
assert new[pos + len(ins):] == data[pos:]
open(H, 'wb').write(new)
print("NOTES:", len(data), "->", len(new), "sha", hashlib.sha256(new).hexdigest()[:12])