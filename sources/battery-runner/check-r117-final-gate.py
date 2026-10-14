"""check-r117-final-gate.py — RUN 117: the self-bootstrap final gate.

The registered r114/r115/r116 form: the run's claims-row + entry are
APPENDED first, then this gate file commits last (the only RED expected
at first run = tree-clean while the gate file itself is untracked; clears
at the bootstrap commit).

The gate's needles (r117-specific):
  A. the sweep-20 record exists, err-null at every leg, census = 36,
     chains 8 (epoch_chain_equal + tokenhead cert hold)
  B. the five instruments exist on disk (watch/clone/prefire/scope/
     record)
  C. NOTES.md carries the run-117 entry needles (bus-source mechanism,
     dual-control, base/instruct covariate, D75, B-BUS-3)
  D. CLAIMS.json gained exactly 1 row this run (97 -> 98, pure-append
     sha-chain continuity: row sha_prev == the a1185dce3a17 ledger hash)
  E. HANDOFF.md carries the run-117 prepend
  F. git status: tree-clean at the bootstrap commit (the gate's own
     file the only expected untracked at first run)
"""
import json
import os
import subprocess
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     '..', '..'))
BR = os.path.join(ROOT, 'sources', 'battery-runner')
fails = []

# A. the sweep-20 record
rec_path = os.path.join(BR, 'results', 'r117-watch-sweep20.json')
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
          "| err-null:", not errs, "| epoch_chain_equal",
          rec['epoch_chain_equal'], "| thd cert",
          rec['tokenhead_certificate_holds'])
    if errs or census['total'] != 36 or not rec['epoch_chain_equal'] \
            or not rec['tokenhead_certificate_holds']:
        fails.append(f"sweep-20 record: errs {errs} census {census}")
else:
    fails.append("sweep-20 record missing")

# B. the five instruments
for fn in ['watch-sweep20-r117.py', 'clone-sweep20-r117.py',
           'prefire-sweep20-r117.py', 'check-sweep20-record-r117.py',
           'check-sweep20-clone-scope-r117.py']:
    p = os.path.join(BR, fn)
    if not os.path.exists(p):
        fails.append(f"instrument missing: {fn}")
print("B. instruments", "OK" if not fails else f"PARTIAL ({len(fails)} fails so far)")

# C. NOTES needles
notes = open(os.path.join(ROOT, 'NOTES.md'), encoding='utf-8').read()
needed = ["research cron run 117", "BUS-SOURCE MECHANISM READ",
          "DUAL-CONTROL face", "BASE/INSTRUCT covariate",
          "D75 counted-replace", "B-BUS-3",
          "(elapsed since last entry: 1h 4m; gap-cause: run-adjacent (<2h))"]
for nd in needed:
    if nd not in notes:
        fails.append(f"NOTES needle missing: {nd}")
i117 = notes.find("research cron run 117")
i116 = notes.find("research cron run 116")
if not (0 <= i117 < i116):
    fails.append("NOTES ordering broken")
print("C. NOTES needles",
      "OK" if not any('NOTES' in f or 'ordering' in f for f in fails) else "RED")

# D. the claims row
with open(os.path.join(BR, 'CLAIMS.json')) as f:
    rows = json.load(f)
if len(rows) != 98:
    fails.append(f"claims rows {len(rows)} != 98")
last = rows[-1] if rows else {}
if last.get('claim_id') != 'battery-P6-r117-bus-source-mechanism-sweep20':
    fails.append("last row claim_id mismatch")
if last.get('sha_prev') != 'a1185dce3a1784d3':
    fails.append(f"sha chain broken: {last.get('sha_prev')}")
print("D. claims row", len(rows), "OK" if not any('claims' in f or 'sha chain' in f or 'row' in f for f in fails) else "RED")

# E. HANDOFF
ho = open(os.path.join(ROOT, 'HANDOFF.md'), encoding='utf-8').read()
j117 = ho.find("run 117")
j116 = ho.find("run 116")
if not (0 <= j117 < j116):
    fails.append("HANDOFF ordering broken")
if "SWEEP-20" not in ho:
    fails.append("HANDOFF sweep-20 needle missing")
print("E. HANDOFF", "OK" if not any('HANDOFF' in f for f in fails) else "RED")

# F. git status
r = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT,
                   capture_output=True, text=True)
dirty = [l for l in r.stdout.splitlines() if l.strip()]
# at the bootstrap commit the gate file itself is the only expected entry
unexpected = [l for l in dirty
              if 'check-r117-final-gate.py' not in l]
if unexpected:
    fails.append(f"dirty tree: {unexpected}")
print("F. git status:", "CLEAN (gate file bootstrap only)" if not unexpected
      else f"DIRTY {unexpected}")

if fails:
    print("FINAL GATE RED:")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print("FINAL GATE R117 GREEN")