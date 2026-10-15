"""append-notes-r128.py — the r109 anchor form + D82 ride-along + run-128
token idempotence, the r127 appender adapted: the anchor needle = the r127
heading's FIRST line edge-to-edge, count==1 asserted (the r127 generation
landed CLEAN, no double-heading: the D82 state is r121-specific); the
temporal line computed at append time."""
import hashlib, subprocess, sys, os

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 128'
ENTRY_PATH = ('/Users/curtisfox/.hermes/cache/scratch/'
              'r128-entry-block.md')
HEADING = (
    b"# 2026-10-15, research cron run 128 (~2x:xx-2x:xx AEDT) "
    b"\xe2\x80\x94 SWEEP-30 LANDED\n"
    b"# + THE ASSISTANT-AXIS FULL RENDERS (both family papers read at\n"
    b"# FULL-RENDER level: 00545's privileged-null mechanism + 07852's\n"
    b"# Assistant-core anatomy; the q-space cell STAYS empty at zero\n"
    b"# provenance/harness stems across 206K chars) + D88 REGISTERED\n"
    b"# (the EXPECTATION-FROM-BYTES rule \xe2\x80\x94 the D87 lesson extended:\n"
    b"# expectations are needles too\n")

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print("ABORT: run-128 token already present - refusing double append.")
    sys.exit(1)

# --- the D82 ride-along: the poison needle's state, asserted BOTH ways ---
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
n121_pre = data.count(needle121)
assert n121_pre == 2, (
    f"D82 ride-along pre-insert count {n121_pre} != 2 - ABORT")
pos121a = data.find(needle121)
pos121b = data.find(needle121, pos121a + 1)
assert data[pos121a:pos121a + len(needle121)] == \
       data[pos121b:pos121b + len(needle121)], "the two copies differ"
assert pos121a < pos121b, "first r121 copy not topmost"

# --- the D79 anchor: the r127 first line, count EXACTLY 1 (probed live
# against the bytes before this assert was written — the D88 rule) ---
needle = ("# 2026-10-15, research cron run 127 (~20:1x-2x:xx AEDT) "
          "\u2014 SWEEP-29 LANDED\n").encode()
n_anchors = data.count(needle)
assert n_anchors == 1, (
    f"r127 anchor count {n_anchors} != 1 - ABORT (re-derive: a ghost "
    "may exist on THIS heading; the D82 rule never trusts count==1 "
    "blind)")
pos = data.find(needle)

# --- the temporal line, computed AT append time ---
out = subprocess.run(['python3',
                      '/Users/curtisfox/agentworld/sources/'
                      'temporal-handoff.py'],
                     capture_output=True, text=True)
tline = out.stdout.strip()
print("temporal line at append:", tline)
if not tline.startswith('(elapsed since last entry:'):
    print("ABORT: temporal-handoff.py did not return its form.")
    sys.exit(1)

entry = open(ENTRY_PATH, 'rb').read()
HEAD_MARK = b'%%TEMPORAL-LINE%%'
assert entry.startswith(HEAD_MARK + b'\n'), (
    "entry block lacks the temporal placeholder at top (rail 1)")
entry_final = entry.replace(HEAD_MARK + b'\n', b'', 1)
assert not entry_final.startswith(b'# 2026-10-15, research cron'), (
    "D82: block file still carries a heading copy - ABORT")
assert entry_final.startswith(b'THE RUN (two lanes'), (
    "entry final must open with the entry body")

head_block = HEADING + tline.encode() + b'\n' + entry_final
new = data[:pos] + head_block + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(head_block) + 1:] == data[pos:]
# --- post-insert censuses ---
assert new.count(b'research cron run 128') == 1
assert new.count(needle121) == 2, "the r121 poison state drifted"
assert new.count(needle) == 1, "the r127 anchor state drifted"
open(H, 'wb').write(new)
open('/Users/curtisfox/.hermes/cache/scratch/r128-append-temporal.txt',
     'w').write(tline)
print("NOTES.md:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])