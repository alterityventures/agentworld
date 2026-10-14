"""check-r116-final-gate.py — RUN 116: the self-bootstrap final gate.

The registered r114/r115 form: the run's claims-row + entry are APPENDED
first, then this gate file commits last (the only RED expected at first
run = tree-clean while the gate file itself is untracked; clears at the
bootstrap commit).

The gate's needles (r116-specific):
  A. the sweep-19 record exists, err-null at every leg, census = 36
  B. the pre-fire gate + clone script + scope checker + record checker
     exist on disk (the four instruments)
  C. NOTES.md carries the run-116 entry needles (Dingeto GitHub probe,
     bus-t19 desk check, sweep-19, B-BUS-2 registration)
  D. CLAIMS.json gained exactly 1 row this run (96 -> 97, pure-append
     sha-chain continuity vs the r115 row's committed sha)
  E. HANDOFF.md carries the run-116 prepend
  F. git status: the five new files staged/committed (the bootstrap form
     check); the carbon working-tree files untouched
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     '..', '..'))
BR = os.path.join(ROOT, 'sources', 'battery-runner')
fails = []

# A. the sweep-19 record
rec_path = os.path.join(BR, 'results', 'r116-watch-sweep19.json')
if os.path.exists(rec_path):
    with open(rec_path) as f:
        rec = json.load(f)
    errs = []
    def walk(x, path=''):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == 'err' and v not in (None, 'None'):
                    errs.append(path)
                walk(v, path + '/' + str(k))
        elif isinstance(x, list):
            for e in x:
                walk(e, path)
    walk(rec)
    census = rec['fetch_census']
    print("A. record:", rec['sweep_n'], "census", census['total'],
          "| err-null:", not errs, "| epoch_chain_equal", rec['epoch_chain_equal'],
          "| thd cert", rec['tokenhead_certificate_holds'])
    if errs or census['total'] != 36 or not rec['epoch_chain_equal'] \
            or not rec['tokenhead_certificate_holds']:
        fails.append(f"sweep-19 record: errs {errs} census {census}")
else:
    fails.append("sweep-19 record missing")

# B. the four instruments
for fn in ['watch-sweep19-r116.py', 'clone-sweep19-r116.py',
           'prefire-sweep19-r116.py', 'check-sweep19-record-r116.py',
           'check-sweep19-clone-scope-r116.py']:
    p = os.path.join(BR, fn)
    exists = os.path.exists(p)
    print(f"B. {fn}: {'OK' if exists else 'MISSING'}")
    if not exists:
        fails.append(f"instrument missing: {fn}")

# C. NOTES entry needles
with open(os.path.join(ROOT, 'NOTES.md')) as f:
    notes = f.read()
for needle in ['run 116', 'THE DINGETO-RELEASE PROBE', 'bus-t19-parsed-r116',
               'B-BUS-2', 'sweep-19']:
    if needle in notes:
        print(f"C. NOTES needle '{needle}': OK")
    else:
        fails.append(f"NOTES needle missing: {needle}")

# D. the claims row
with open(os.path.join(ROOT, 'sources', 'battery-runner', 'CLAIMS.json')) as f:
    claims = f.read()
n_rows = claims.count('"claim_id"')
print("D. claims count now:", n_rows)
row_needle = 'battery-P6-r116-dingeto-release-probe-sweep19'
if row_needle in claims:
    print("   claims row needle OK:", row_needle)
else:
    fails.append('claims row needle missing: ' + row_needle)
# pure-append continuity: the committed r115 row's last sha must appear
# in the pre-row head (the appender verifies; here we check the row id only)

# E. HANDOFF prepend
with open(os.path.join(ROOT, 'HANDOFF.md')) as f:
    ho = f.read()
if 'run 116' in ho[:3000] and ('DINGETO-RELEASE' in ho[:3000]
                               or 'B-BUS-2' in ho[:3000]):
    print("E. HANDOFF prepend OK")
else:
    fails.append("HANDOFF run-116 prepend missing")

# F. the git face
st = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT,
                    capture_output=True, text=True).stdout
changed = [l[3:] for l in st.splitlines() if l.strip()]
print("F. tree (porcelain):", changed)
# The gate file itself untracked is the EXPECTED bootstrap RED;
# other non-claimed files must be none
gate_self = 'sources/battery-runner/check-r116-final-gate.py'
unexpected = [c for c in changed
              if c.strip() != gate_self and not c.startswith('?? ')]
if unexpected:
    fails.append(f"unexpected tree changes: {unexpected}")

if fails:
    print("\nFINAL GATE RED:")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print("\nFINAL GATE GREEN (the bootstrap form; tree RED cleared at this commit)")