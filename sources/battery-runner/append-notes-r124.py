r"""append-notes-r124.py — the registered r109 anchor form, run-124 token,
inheriting the D82-adapted anchor discipline (the r122/r123 registered
form): the anchor needle for THIS insert is the r123 heading's FIRST line
edge-to-edge, CERTIFIED count==1 against the live bytes (the probe
pinned the count at 1 and byte-pos 318,779 pre-authoring; the count==1
form is safe for exactly this needle, per the D82 rule "re-derive the
count from the live bytes"); the D82 poison-state ride-along (the r121
first line at count==2, byte-identical copies, topmost first) asserted
LIVE at both pre- and post-insert states.

RULE (rail 1): every entry opens just under its heading with the
one-line output of `python3 ~/agentworld/sources/temporal-handoff.py`,
verbatim. D79 lesson APPLIED: boundary-complete, edge-to-edge needle.
D82 lesson APPLIED: block file must NOT start with a heading copy
(the transport-marker ghost's class) — asserted; the r124 heading is
composed in THIS producer, exactly once. Tail byte-frozen.
Idempotence-gated on the run-124 token.
NOTE: the temporal line is recomputed AT APPEND TIME and persisted to
scratch for the lint's register (the B-leg reads the appender's own
registered capture, the r123 form).
"""
import hashlib, subprocess, sys, os

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 124'
ENTRY_PATH = ('/Users/curtisfox/.hermes/cache/scratch/'
              'r124-entry-block.md')
HEADING = (
    b"# 2026-10-15, research cron run 124 (~16:0x-17:1x AEDT) "
    b"\xe2\x80\x94 SWEEP-26 LANDED\n"
    b"# + THE KT SOURCE READ (the B-PROP-1 cell confirmed empty at\n"
    b"# source level) + D84 REGISTERED (the vacuous-pass class: the\n"
    b"# scope checker's inert WRITE leg)\n")

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print("ABORT: run-124 token already present - refusing double append.")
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

# --- the D79 anchor: the r123 first line, count EXACTLY 1 (certified
# against the live bytes at probe time AND re-derived here) ---
needle = ("# 2026-10-15, research cron run 123 (~12:0x-14:2x AEDT) "
          "\u2014 SWEEP-25 LANDED\n").encode()
n_anchors = data.count(needle)
assert n_anchors == 1, (
    f"r123 anchor count {n_anchors} != 1 - ABORT (re-derive: a ghost "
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
if b'%%TEMPORAL-LINE%%' not in entry:
    print("ABORT: entry block lacks the temporal placeholder.")
    sys.exit(1)
assert entry.endswith(b'%%TEMPORAL-LINE%%'), "placeholder not at tail"
entry_final = entry[:-len(b'%%TEMPORAL-LINE%%')].rstrip(b'\n')
# D82 RULE: block file must NOT start with its own heading copy
assert not entry_final.startswith(
    b'# 2026-10-15, research cron'), (
    "D82: block file still carries a heading copy - ABORT")

head_block = HEADING + tline.encode() + b'\n' + entry_final
assert b'%%TEMPORAL-LINE%%' not in head_block

new = data[:pos] + head_block + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(head_block) + 1:] == data[pos:]
# --- post-insert censuses ---
assert new.count(b'research cron run 124') == 1
assert new.count(needle121) == 2, "the r121 poison state drifted"
assert new.count(needle) == 1, "the r123 anchor state drifted"
open(H, 'wb').write(new)
open('/Users/curtisfox/.hermes/cache/scratch/r124-append-temporal.txt',
     'w').write(tline)
print("NOTES.md:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])