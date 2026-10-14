r"""append-notes-r121.py — the registered r109 anchor form, run-121 token.

RULE (rail 1): every entry opens just under its heading with the one-line
output of `python3 ~/agentworld/sources/temporal-handoff.py`, verbatim.
D79 lesson APPLIED: the anchor needle = the LIVE r120 heading's FIRST line
COMPLETE — from '# 2026-10-15, research cron run 120' through its
terminating newline, i.e. a line-EDGE-to-EDGE needle, never an interior
line fragment. Insert the new entry block ABOVE it. Tail byte-frozen.
Idempotence-gated on the run-121 token.
NOTE: this appender uses explicit try/FileNotFoundError for the absent-
scratch case per the D80 registration (the retired if-False form is NOT
used — the r120 registration's own instruction).
"""
import hashlib, subprocess, sys, os

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 121'
ENTRY_PATH = '/Users/curtisfox/.hermes/cache/scratch/r121-entry-block.md'
SCRATCH = '/Users/curtisfox/.hermes/cache/scratch'

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print("ABORT: run-121 token already present — refusing double append.")
    sys.exit(1)

# --- the temporal line, computed AT append time, INSERTED AT THE TOP ---
out = subprocess.run(['python3',
                      '/Users/curtisfox/agentworld/sources/temporal-handoff.py'],
                     capture_output=True, text=True)
tline = out.stdout.strip()
print("temporal line:", tline)
if not tline.startswith('(elapsed since last entry:'):
    print("ABORT: temporal-handoff.py did not return its registered form.")
    sys.exit(1)

entry = open(ENTRY_PATH, 'rb').read()
if b'%%TEMPORAL-LINE%%' not in entry:
    print("ABORT: entry block lacks the temporal placeholder.")
    sys.exit(1)

# the placeholder is the block file's LAST line WITHOUT a trailing
# newline (the write_file transport form; byte-probed) — strip it
# exactly, leaving the transport marker nowhere in the final bytes
assert entry.endswith(b'%%TEMPORAL-LINE%%'), "placeholder not at tail"
entry_final = entry[:-len(b'%%TEMPORAL-LINE%%')].rstrip(b'\n')
# re-open with the SAME placeholder line at the TOP (just under the
# heading, per rail 1): the block file carries the placeholder at its
# tail only for transport; the registered form computes it live and
# prepends it to the heading.
headed = (b'# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) \xe2\x80\x94 '
          b'SWEEP-23 + THE\n# WHITESPACE SUBFAMILY + THE PROPRIOCEPTION FULL '
          b'READ (the watch\'s\n# SEVENTEENTH maintenance read, chains ELEVEN; '
          b'the D74 rule\'s SEVENTH\n# ordinary exercise: watch-sweep23-r120.py '
          b'authored BY NAME \xe2\x80\x94 28 counted\n# replaces \xe2\x80\x94 '
          b'prefire 11/11 GREEN at ZERO fetches BEFORE the fire; the fire\n'
          b'# CLEAN at every layer: org 5,136 exactly 0/0 TWENTY-FOURTH '
          b'consecutive;\n# tokenhead TWELFTH 1/1/1 set-equal vs ALL ELEVEN '
          b'chains [r106..r119];\n# 2_epoch SIXTEENTH 4,678 chain-equal; '
          b'law-fit 14/14; certified five 0/0\n# TWENTY-FIFTH; hole rider '
          b'THIRTEENTH 30/9/21/0/0; d25 (27,25); d1 2,262/\n# 2,162 +100; '
          b'naming-era NO-CHANGE NINTH 70/469; every leg err null;\n'
          b'# census 36 = the record\'s own arithmetic; record checker re-read '
          b'ALL\n# TWELVE on-disk records GREEN)\n')
head_block = (headed + tline.encode() + b'\n'
              + entry_final)
assert b'%%TEMPORAL-LINE%%' not in head_block

# --- the D79-COMPLETE anchor: the r120 heading's FIRST line, edge-to-edge ---
needle = ('# 2026-10-15, research cron run 120 (~06:5x-08:0x AEDT) \u2014 SWEEP-22 + THE\n'
          ).encode()
assert data.count(needle) == 1, (
    f"anchor needle count != 1: {data.count(needle)}")
pos = data.find(needle)

new = data[:pos] + head_block + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(head_block) + 1:] == data[pos:]
open(H, 'wb').write(new)
print("NOTES.md:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])