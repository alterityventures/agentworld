"""check-r118-final-gate.py — the self-bootstrap form (the r114/r115/r116/
r117 protocol landed at the run's close). Reads: (A) the sweep-21 record's
own legs; (B) the run's instruments on disk; (C) the NOTES needles; (D)
the claims row 99 + sha chain; (E) HANDOFF r118 first; (F) tree clean at
the bootstrap commit. RED-on-first-run expected ONLY for the gate file
itself untracked — cleared by this commit."""
import json, os, subprocess, sys, hashlib

R = '/Users/curtisfox/agentworld/sources/battery-runner/results'
BR = '/Users/curtisfox/agentworld/sources/battery-runner'
fails = []

# A. the sweep-21 record
d = json.load(open(f'{R}/r118-watch-sweep21.json'))
if not (d['run'] == 118 and d['sweep_n'] == 21 and d['maintenance_read_n'] == 15
        and d['fetch_census']['total'] == 36 and d['org']['unique'] == 5136
        and d['org']['n_new'] == 0 and d['org']['n_gone'] == 0
        and d['org']['err'] is None and d['epoch_chain_equal']
        and d['tokenhead_certificate_holds']
        and d['law_fit_exact_n'] == 14 and not d['law_fit_misses']):
    fails.append("A. sweep-21 record legs fail")
else:
    print("A. sweep-21 record legs OK (5136 0/0, chain-equal, thd-cert, census 36)")

# headline record
h = json.load(open(f'{R}/r118-headline.json'))
n_err = 0
def count_errs(x):
    global n_err
    if isinstance(x, dict):
        if 'err' in x and x['err'] is not None:
            n_err += 1
        for v in x.values():
            count_errs(v)
    elif isinstance(x, list):
        for v in x:
            count_errs(v)
count_errs(h)
print("A2. headline err-nonnull legs:", n_err)
if n_err:
    fails.append(f"A2. headline carries {n_err} non-null errs")

# B. the instruments on disk
inst = ['watch-sweep21-r118.py', 'clone-sweep21-r118.py',
        'check-sweep21-record-r118.py', 'append-claims-r118.py',
        'append-notes-r118.py', 'append-entries-r118.py',
        'prepend-handoff-r118.py', 'lint-r118.py',
        'repair-r118-anchor.py', 'repair-r118-anchor2.py',
        'repair-r118-anchor3.py', 'repair-r118-anchor4.py']
for i in inst:
    if not os.path.exists(f'{BR}/{i}'):
        fails.append(f"B. missing {i}")
if not fails:
    print("B. instruments OK (12 files)")

# C. NOTES needles
notes = open('/Users/curtisfox/agentworld/NOTES.md', 'rb').read()
REPEATED = '# 2026-10-15, research cron run 118 (~03:2x-04:1x AEDT) \u2014 THE O-FACE'
c_checks = [
    (REPEATED.encode(), 1),  # the D79-lesson needle: unique, boundary-complete
    (b'REPAIRED in-run under D79', None),  # exact entry wording (the FENCE line)
    (b"## D79 (the appender's own split-anchor", None),
    (b'NEW B-BUS-4 0.8', None),  # exact entry-form needle
    (b'(elapsed since last entry: 1h 15m; gap-cause: run-adjacent (<2h))', None),
    ('# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n# BUS-SOURCE MECHANISM READ'.encode(), 1),
]
for needle, exp in c_checks:
    n = notes.count(needle)
    ok = (n >= 1) if exp is None else (n == exp)
    if not ok:
        fails.append(f"C. NOTES needle fail {needle[:40]} count {n} (expect {exp})")
i118 = notes.find(b'research cron run 118')
i117 = notes.find(b'research cron run 117')
if not (0 < i118 < i117):
    fails.append("C. NOTES ordering fail")
if not fails:
    print("C. NOTES needles OK (r118 above r117, D79 census, temporal line, r117 intact)")

# D. the claims row 99
claims = json.load(open(f'{BR}/CLAIMS.json'))
if len(claims) != 99:
    fails.append(f"D. claims rows {len(claims)} != 99")
last = claims[-1]
if last.get('claim_id') != 'battery-P6-r118-oface-arithmetic-sweep21':
    fails.append("D. last claim id mismatch")
if last.get('sha_prev') != '27bc7eb1292f39a6':
    fails.append("D. sha_prev mismatch")
print("D. claims row 99 OK" if not any(f.startswith('D.') for f in fails) else "D. FAIL")

# E. HANDOFF r118 first
ho = open('/Users/curtisfox/agentworld/HANDOFF.md').read()
if 'run 118 (~03:2x-04:1x AEDT)' not in ho.split('# 2026-10-15')[0] and not ho.lstrip().startswith('# 2026-10-15, research cron run 118'):
    fails.append("E. HANDOFF r118 not first")
else:
    print("E. HANDOFF r118 first OK")

# F. tree clean
out = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True,
                     cwd='/Users/curtisfox/agentworld')
lines = [l for l in out.stdout.splitlines() if l.strip()]
if lines:
    print("F. git status: DIRTY", lines[:6])
    if len(lines) > 1 or not lines[0].endswith('.py'):
        fails.append(f"F. dirty tree: {lines[:6]}")
else:
    print("F. tree clean")

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 118 registered at its bootstrap commit")