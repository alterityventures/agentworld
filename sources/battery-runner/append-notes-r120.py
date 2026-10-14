r"""append-notes-r120.py — the registered r109 anchor form, run-120 token.

RULE (rail 1): every entry opens just under its heading with the one-line
output of `python3 ~/agentworld/sources/temporal-handoff.py`, verbatim.
D79 lesson APPLIED: the anchor needle = the LIVE r119 heading's FIRST line
COMPLETE — from '# 2026-10-15, research cron run 119' through its
terminating newline, i.e. a line-EDGE-to-EDGE needle, never an interior
line fragment. Insert the new entry block ABOVE it. Tail byte-frozen.
Idempotence-gated on the run-120 token.
"""
import hashlib, subprocess, sys

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 120'
ENTRY_PATH = '/Users/curtisfox/.hermes/cache/scratch/r120-entry-block.md'

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print("ABORT: run-120 token already present — refusing double append.")
    sys.exit(1)

entry = open(ENTRY_PATH, 'rb').read()
if b'%%TEMPORAL-LINE%%' not in entry:
    print("ABORT: entry block lacks the temporal placeholder.")
    sys.exit(1)

# --- the temporal line, computed AT append time ---
out = subprocess.run(['python3',
                      '/Users/curtisfox/agentworld/sources/temporal-handoff.py'],
                     capture_output=True, text=True)
tline = out.stdout.strip()
print("temporal line:", tline)
if not tline.startswith('(elapsed since last entry:'):
    print("ABORT: temporal-handoff.py did not return its registered form.")
    sys.exit(1)

entry_final = entry.replace(b'%%TEMPORAL-LINE%%', tline.encode())
assert b'%%TEMPORAL-LINE%%' not in entry_final

# --- the D79-COMPLETE anchor: the r119 heading's FIRST line, edge-to-edge ---
needle = ('# 2026-10-15, research cron run 119 (~05:0x-06:0x AEDT) \u2014 THE COMPRESSION\n'
          ).encode()
assert data.count(needle) == 1, f"anchor needle count != 1: {data.count(needle)}"
pos = data.find(needle)

new = data[:pos] + entry_final + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(entry_final) + 1:] == data[pos:]
open(H, 'wb').write(new)
print("NOTES.md:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])