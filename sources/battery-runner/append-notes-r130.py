#!/usr/bin/env python3
"""append-notes-r130.py — the r109 anchor form + D82 ride-along + run-130
token idempotence: the anchor needle = the r129 heading's FIRST line
edge-to-edge, count==1 asserted (probe-r130-needles read the count as 1
against the bytes BEFORE this file was composed — the D88 rule); the
temporal line computed at append time."""
import hashlib, subprocess, sys, os

H = '/Users/curtisfox/agentworld/NOTES.md'
TOKEN = b'research cron run 130'
ENTRY_PATH = ('/Users/curtisfox/.hermes/cache/scratch/'
              'r130-entry-block.md')
HEADING = (
    b"# 2026-10-16, research cron run 130 (~00:1x-0x:xx AEDT) "
    b"\xe2\x80\x94 THE COMPANION READ LANDED\n"
    b"# (2605.25459v1 'From Simulation to Enaction', G.+Lindsey, v1-only,\n"
    b"# full render: the entropy signature of ACTING + the beta-intercept\n"
    b"# format gate + the user-token KV intent channel; explicit != implicit\n"
    b"# mechanism) + THE SELF-MODELS DEEP READ (07_rho_record prereg+results:\n"
    b"# the exact-Bayes-floor convergence with its OWN preregistered\n"
    b"# falsifiers exercised honestly \xe2\x80\x94 P1/P2/P4 confirmed, P3's strict form\n"
    b"# FALSIFIED as registered; MASTER.md = the two-courts theory, the\n"
    b"# harness-vs-weights frontier's missing theory wing) + THE FG RELEASE-\n"
    b"# FACE CENSUS (zero harness-telemetry in the shipped code; the who-\n"
    b"# spoke lever stays surface-string only) + D90 REGISTERED (the in-\n"
    b"# flight-injection class: an instruction smuggled INSIDE a worked\n"
    b"# example, aimed at the capture's READER\n")

data = open(H, 'rb').read()

# --- idempotence gate ---
if TOKEN in data:
    print('ABORT: run-130 token already present - refusing double append.')
    sys.exit(1)

# --- the D82 ride-along: the poison needle's state, asserted BOTH ways ---
needle121 = ('# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) '
             '\u2014 SWEEP-23 + THE\n').encode()
n121_pre = data.count(needle121)
assert n121_pre == 2, (
    f'D82 ride-along pre-insert count {n121_pre} != 2 - ABORT')
pos121a = data.find(needle121)
pos121b = data.find(needle121, pos121a + 1)
assert data[pos121a:pos121a + len(needle121)] == \
       data[pos121b:pos121b + len(needle121)], 'the two copies differ'
assert pos121a < pos121b, 'first r121 copy not topmost'

# --- the D79 anchor: the r129 first line, count EXACTLY 1 (derived
# live: probe-r130-needles.py read the count as 1 against the bytes) ---
needle = ('# 2026-10-15, research cron run 129 (~2x:xx-2x:xx AEDT) '
          '\u2014 SWEEP-31 LANDED\n').encode()
n_anchors = data.count(needle)
assert n_anchors == 1, (
    f'r129 anchor count {n_anchors} != 1 - ABORT (re-derive: a ghost '
    'may exist on THIS heading; the D82 rule never trusts count==1 blind)')
pos = data.find(needle)

# --- the temporal line, computed AT append time ---
out = subprocess.run(['python3',
                      '/Users/curtisfox/agentworld/sources/'
                      'temporal-handoff.py'],
                     capture_output=True, text=True)
tline = out.stdout.strip()
print('temporal line at append:', tline)
if not tline.startswith('(elapsed since last entry:'):
    print('ABORT: temporal-handoff.py did not return its form.')
    sys.exit(1)

entry = open(ENTRY_PATH, 'rb').read()
HEAD_MARK = b'%%TEMPORAL-LINE%%'
assert entry.startswith(HEAD_MARK + b'\n'), (
    'entry block lacks the temporal placeholder at top (rail 1)')
entry_final = entry.replace(HEAD_MARK + b'\n', b'', 1)
assert not entry_final.startswith(b'# 2026-10-16, research cron'), (
    'D82: block file still carries a heading copy - ABORT')
assert entry_final.startswith(b'THE RUN (two lanes'), (
    'entry final must open with the entry body')

head_block = HEADING + tline.encode() + b'\n' + entry_final
new = data[:pos] + head_block + b'\n' + data[pos:]
# --- tail byte-freeze ---
assert new[pos + len(head_block) + 1:] == data[pos:]
# --- post-insert censuses ---
assert new.count(b'research cron run 130') == 1
assert new.count(needle121) == 2, 'the D82 ride-along state drifted'
assert new.count(needle) == 1, 'the r129 anchor state drifted'
open(H, 'wb').write(new)
open('/Users/curtisfox/.hermes/cache/scratch/r130-append-temporal.txt',
     'w').write(tline)
print('NOTES.md:', len(data), '->', len(new), 'bytes',
      'sha', hashlib.sha256(new).hexdigest()[:12])