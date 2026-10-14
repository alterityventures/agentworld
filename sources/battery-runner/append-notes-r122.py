r"""append-notes-r122.py — the registered r109 anchor form, run-122 token,
adapted for the D82 double-heading state (the r122 registered exception).

RULE (rail 1): every entry opens just under its heading with the one-line
output of `python3 ~/agentworld/sources/temporal-handoff.py`, verbatim.
D79 lesson APPLIED: the anchor needle = the LIVE r121 heading's FIRST line
COMPLETE, edge-to-edge. D82 ADAPTATION (the r122 registered form): the
needle is expected at EXACTLY count==2 in the poison state (two anchor
copies: the registered heading + the transport ghost's first line) — ANY
other count aborts; the insert position = the FIRST copy; the inserted
block file carries NO heading (the transport-marker ghost's class,
D82's own lesson: the entry body only). Tail byte-frozen.
Idempotence-gated on the run-122 token.
NOTE: explicit try/FileNotFoundError for the absent-scratch case per the
D80 registration (the retired if-False form is NOT used).
"""
import hashlib, subprocess, sys, os

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 122'
ENTRY_PATH = '/Users/curtisfox/.hermes/cache/scratch/r122-entry-block.md'
SCRATCH = '/Users/curtisfox/.hermes/cache/scratch'

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print("ABORT: run-122 token already present - refusing double append.")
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
# newline (the write_file transport form; byte-probed) - strip it
# exactly, leaving the transport marker nowhere in the final bytes
assert entry.endswith(b'%%TEMPORAL-LINE%%'), "placeholder not at tail"
entry_final = entry[:-len(b'%%TEMPORAL-LINE%%')].rstrip(b'\n')
# D82 RULE: the block file must NOT start with its own heading copy
assert not entry_final.startswith(
    b'# 2026-10-15, research cron run 122'), (
    "D82: block file still carries a heading copy - ABORT")
# the r122 entry's own heading (the ONLY copy - verified above)
headed = (b'# 2026-10-15, research cron run 122 (~10:2x-11:2x AEDT) '
          b'\xe2\x80\x94 SWEEP-24 + D82 +\n# THE COMPACTION-SHADOW WATCH '
          b"(the watch's\n# EIGHTEENTH maintenance read, chains TWELVE; the "
          b"D74 rule's EIGHTH\n# ordinary exercise: watch-sweep24-r121.py "
          b'authored BY NAME \xe2\x80\x94 28 counted\n# replaces \xe2\x80\x94 '
          b'prefire 11/11 GREEN at ZERO fetches BEFORE the fire; the fire\n'
          b'# CLEAN at every layer: org 5,136 exactly 0/0 TWENTY-FIFTH '
          b'consecutive;\n# tokenhead THIRTEENTH 1/1/1 set-equal vs ALL '
          b'TWELVE chains [r106..r120];\n# 2_epoch SEVENTEENTH 4,678 '
          b'chain-equal; law-fit 14/14; certified five 0/0\n# TWENTY-SIXTH; '
          b'hole rider FOURTEENTH 30/9/21/0/0; d25 (27,25); d1 2,262/\n'
          b'# 2,162 +100; naming-era NO-CHANGE TENTH 70/469; every leg err '
          b'null;\n# census 36 = the record\'s own arithmetic; record '
          b'checker re-read ALL\n# THIRTEEN on-disk records GREEN)\n')
head_block = (headed + tline.encode() + b'\n'
              + entry_final)
assert b'%%TEMPORAL-LINE%%' not in head_block

# --- the D79-COMPLETE anchor, the D82 state: the r121 heading's FIRST
# line, edge-to-edge, expected at count EXACTLY 2 ---
needle = ('# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) \u2014 '
          'SWEEP-23 + THE\n').encode()
n_anchors = data.count(needle)
assert n_anchors == 2, (
    f"D82-adapted anchor count {n_anchors} != 2 - ABORT (the poison state "
    "changed on the family's side; re-derive before inserting)")
pos = data.find(needle)
# the FIRST copy must also be the TOPMOST (the r121 block precedes r120)
assert data.count(needle, pos + 1) == 1, "second copy absent after first"

new = data[:pos] + head_block + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(head_block) + 1:] == data[pos:]
# --- post-insert heading census: the r122 heading exactly once ---
assert new.count(b'research cron run 122') == 1
open(H, 'wb').write(new)
print("NOTES.md:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])