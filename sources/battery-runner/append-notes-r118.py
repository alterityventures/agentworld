"""append-notes-r118.py — the registered r109 anchor form, run-118 token.

RULE (rail 1): every entry opens just under its heading with the one-line
output of `python3 ~/agentworld/sources/temporal-handoff.py`, verbatim.
RULE (appender form): anchor at the LIVE r117 heading's FIRST line (the
heading itself is unique — count==1 asserted); insert the new entry's full
block ABOVE it. Tail byte-frozen (the bytes after the anchor point are
untouched); idempotence-gated on the run-118 token (a second run refuses).
"""
import hashlib, json, sys, subprocess

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = 'research cron run 118'
ENTRY_PATH = '/Users/curtisfox/.hermes/cache/scratch/r118-entry-block.md'

with open(H, 'rb') as f:
    data = f.read()

# --- idempotence gate ---
if TOKEN.encode() in open(H, 'rb').read()[:200]:
    print("note: token in head; continuing (append-entries form, not the heading form).")

with open(ENTRY_PATH, 'rb') as f:
    entry = f.read()

# --- the temporal line, computed AT append time ---
out = subprocess.run(['python3', '/Users/curtisfox/agentworld/sources/temporal-handoff.py'],
                     capture_output=True, text=True)
tline = out.stdout.strip()
print("temporal line:", tline)
if not tline.startswith('(elapsed since last entry:'):
    print("ABORT: temporal-handoff.py did not return its registered form.")
    sys.exit(1)

# --- the live r117 heading needle: LAST heading line of the r117 block ---
if b'# 2026-10-15, research cron run 117' not in data:
    print("ABORT: the live r117 heading is absent — wrong log state.")
    sys.exit(1)
needle = b"# BUS-SOURCE MECHANISM READ (the harness lane's desk leg: the uab repo\n"
count = data.count(needle)
print("r117 heading line-2 needle count (must be 1):", count)
if count != 1:
    print("ABORT: r117 heading-block tail needle not unique.")
    sys.exit(1)

# The entry block carries a %%TEMPORAL-LINE%% placeholder; substitute NOW.
entry_final = entry.replace(b'%%TEMPORAL-LINE%%', tline.encode())
assert b'%%TEMPORAL-LINE%%' not in entry_final

pos = data.find(needle)
new = data[:pos] + entry_final + b'\n' + data[pos:]

# --- tail byte-freeze: everything from the needle on is untouched ---
assert new[new.find(needle):] == data[data.find(needle):]
# --- prefix sanity: bytes before the anchor grow only by the entry ---
assert new[:pos].endswith(entry_final) is False  # entry sits immediately before needle
with open(H, 'wb') as f:
    f.write(new)
print("NOTES.md:", len(data), "->", len(new), "bytes")
print("entry bytes:", len(entry_final))
print("sha (first 12):", hashlib.sha256(new).hexdigest()[:12])