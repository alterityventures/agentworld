r"""append-notes-r126.py — the registered r109 anchor form, run-126 token,
inheriting the D82-adapted anchor discipline (the r122/r123/r124/r125
registered form): the anchor needle for THIS insert is the r125 heading's
FIRST line edge-to-edge, CERTIFIED count==1 against the live bytes (the
probe pins the count pre-authoring; count==1 is safe for exactly this
needle per the D82 rule "re-derive the count from the live bytes"); the
D82 poison-state ride-along (the r121 first line at count==2, byte-
identical copies, topmost first) asserted LIVE at both pre- and
post-insert states.

RULE (rail 1): every entry opens just under its heading with the
one-line output of `python3 ~/agentworld/sources/temporal-handoff.py`,
verbatim — computed AT APPEND TIME. D79 lesson APPLIED: boundary-
complete, edge-to-edge needle. D82 lesson APPLIED: block file must NOT
start with a heading copy — asserted; the r126 heading is composed in
THIS producer, exactly once. Tail byte-frozen. Idempotence-gated on the
run-126 token.
"""
import hashlib, subprocess, sys, os

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 126'
ENTRY_PATH = ('/Users/curtisfox/.hermes/cache/scratch/'
              'r126-entry-block.md')
HEADING = (
    b"# 2026-10-15, research cron run 126 (~18:3x-1x:xx AEDT) "
    b"\xe2\x80\x94 SWEEP-28 LANDED\n"
    b"# + THE CITATION WATCH (2609.38645 canonical re-read: the watch's\n"
    b"# live leg re-exercised, no fire) + D86 REGISTERED (the to-be-state\n"
    b"# probe class: the probe's own expectation derived from the child's\n"
    b"# future instead of the parent's present \xe2\x80\x94 caught at "
    b"count 0\n")

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print("ABORT: run-126 token already present - refusing double append.")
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

# --- the D79 anchor: the r125 first line, count EXACTLY 1 (certified
# against the live bytes AND re-derived here) ---
needle = ("# 2026-10-15, research cron run 125 (~17:1x-18:3x AEDT) "
          "\u2014 SWEEP-27 LANDED\n").encode()
n_anchors = data.count(needle)
assert n_anchors == 1, (
    f"r125 anchor count {n_anchors} != 1 - ABORT (re-derive: a ghost "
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
# the entry block carries the temporal line at its TOP (just under the
# heading, per rail 1) as a placeholder line — replaced with the live
# computed line here.
HEAD_MARK = b'%%TEMPORAL-LINE%%'
# the r126 entry block: the temporal placeholder sits at the TOP (the
# first line of the body) — the r125 form's tail convention inverted
# because this block was composed fresh; BOTH asserts pin the mark.
assert HEAD_MARK in entry, (
    "entry block lacks the temporal placeholder")
assert entry.startswith(HEAD_MARK + b'\n'), (
    "placeholder not at the entry body's top (just under the heading, "
    "per rail 1)")
entry_final = entry.replace(HEAD_MARK + b'\n', b'', 1)
# D82 RULE: block file must NOT start with its own heading copy
assert not entry_final.startswith(
    b'# 2026-10-15, research cron'), (
    "D82: block file still carries a heading copy - ABORT")
assert entry_final.startswith(b'THE RUN (two lanes'), (
    "entry final must open with the entry body (the heading is "
    "composed here)")

head_block = HEADING + tline.encode() + b'\n' + entry_final
new = data[:pos] + head_block + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(head_block) + 1:] == data[pos:]
# --- post-insert censuses ---
assert new.count(b'research cron run 126') == 1
assert new.count(needle121) == 2, "the r121 poison state drifted"
assert new.count(needle) == 1, "the r125 anchor state drifted"
open(H, 'wb').write(new)
open('/Users/curtisfox/.hermes/cache/scratch/r126-append-temporal.txt',
     'w').write(tline)
print("NOTES.md:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])