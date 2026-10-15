#!/usr/bin/env python3
"""check-r125-final-gate.py — the r125 FINAL GATE (the self-bootstrap
form, the r124 pattern: landed AFTER the content commit, committing
last; the ONE expected RED at bootstrap = G3 tree-clean while the gate
file itself is untracked — cleared at the gate's own commit per the
r114/r122/r123/r124 precedent; the re-read at the tip is the two-sided
state).

Cross-run continuity is NOT this gate's business (the D78 rev-2
rule): run-125's own lint-r125 + check-sweep27-record-r124 already
re-derived the invariants at landing. This gate re-reads the LANDING
STATE at gate level:
  G1  the content commit (27fcff1) in history with the run-125 marker
      (the r119 rev-2 form: history, not tree);
  G2  claims rows==106 + last name + the sha chain tail
      (b98a25843ce5edd9 -> [post]);
  G3  tree clean (two-sided: RED expected at bootstrap, cleared at
      the gate's commit);
  G4  the sweep-27 record certificate (census 36, org 5136 0/0,
      epoch chain, tokenhead cert, counters 124/27/21, chain keys
      FIFTEEN-member, the r123 chain member set-equal);
  G5  the NOTES anchor geometry (r125 above the r124 FIRST copy;
      the temporal line verbatim; the D82 r121 count==2 ride-along;
      the r124 anchor count==1);
  G6  HANDOFF r125-first;
  G7  the landing artifacts tracked in the content commit
      (git ls-tree of 27fcff1): the sweep-27 module suite + both
      result jsons + the three r125 producers + the kt experiments
      bundle + the three results tables;
  G8  the kt experiments bundle completeness (22 scripts + the
      manifest + the res tables);
  G9  the D84 fix's carried marker: the r125 scope checker carries
      the with-open write census.
"""
import json, os, subprocess, sys

REP = '/Users/curtisfox/agentworld'
os.chdir(REP)
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

def git(*args):
    return subprocess.run(['git'] + list(args), capture_output=True,
                          text=True).stdout

# G1: the content commit in history (any position — the r119 rev-2 form)
log = git('log', '--format=%H %s', '-20')
g1 = ('27fcff1' in log) and ('RUN 125' in log)
check("G1 content commit in history", g1,
      "27fcff1" if g1 else git('log', '--format=%h %s', '-5')[:200])

# G2: claims
claims = json.load(open('sources/battery-runner/CLAIMS.json'))
check("G2a claims rows==106", len(claims) == 106, str(len(claims)))
check("G2b last name", claims[-1]['name'] ==
      'battery-P6-r125-sweep27-kt-experiments-read', '')
check("G2c sha_prev tail", claims[-1]['sha_prev'] == 'b98a25843ce5edd9',
      claims[-1]['sha_prev'])

# G3: tree clean
st = git('status', '--porcelain')
check("G3 tree clean", st.strip() == '', repr(st[:120]))

# G4: the sweep-27 record certificate
rec = json.load(open('sources/battery-runner/results/r124-watch-sweep27.json'))
c = rec['fetch_census']
s = (c['org'] + c['route_legs'] + c['certified'] + c['certificate_set']
     + c['tokenhead_direct'] + c['d1_cell'] + c['upstream_live'])
check("G4a census 36", s == c['total'] == 36, str(s))
check("G4b org 5136 0/0", rec['org']['unique'] == 5136
      and rec['org']['n_new'] == 0 and rec['org']['n_gone'] == 0, '')
check("G4c epoch chain", rec.get('epoch_chain_equal') is True, '')
check("G4d tokenhead cert", rec.get('tokenhead_certificate_holds') is True,
      '')
check("G4e counters 124/27/21", rec['run'] == 124 and rec['sweep_n'] == 27
      and rec['maintenance_read_n'] == 21, '')
exp_keys = ['set_equal_vs_r%d' % r for r in
            (106, 107, 109, 110, 112, 113, 115, 116, 117, 118, 119, 120,
             121, 122, 123)]
tok_keys_ok = all(
    sorted(k for k in rec['tokenhead_direct'][tok]
           if k.startswith('set_equal_vs')) == exp_keys
    for tok in ('unusedllama', 'unusedqwen', 'unusedllama3370b'))
check("G4f tokenhead chain keys FIFTEEN-member", tok_keys_ok, '')
check("G4g r123 chain member", rec.get('new_legs_r123_set_equal') ==
      {'qwen06': True, 'qwen4b': True, 'qwen14b': True}, '')

# G5: the NOTES anchor geometry
data = open('NOTES.md', 'rb').read()
n125 = b'# 2026-10-15, research cron run 125'
n124 = ('# 2026-10-15, research cron run 124 (~16:0x-17:1x AEDT) '
        '\u2014 SWEEP-26 LANDED\n').encode()
n121 = ('# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) '
        '\u2014 SWEEP-23 + THE\n').encode()
check("G5a r125 entry once, above the r124 FIRST copy",
      data.count(n125) == 1 and 0 < data.find(n125) < data.find(n124),
      f"{data.find(n125)} < {data.find(n124)}")
check("G5b temporal verbatim (1h 8m)",
      b'(elapsed since last entry: 1h 8m; gap-cause: run-adjacent (<2h))'
      in data, '')
check("G5c the D82 r121 count==2 ride-along", data.count(n121) == 2,
      str(data.count(n121)))
check("G5d the r124 anchor count==1", data.count(n124) == 1, '')

# G6: HANDOFF r125-first (the first line edge-to-edge — the D79 form)
hand = open('HANDOFF.md', 'rb').read()
hand_first_line = hand[:hand.find(b'\n')]
check("G6 HANDOFF r125-first",
      hand_first_line == (b'# 2026-10-15, research cron run 125 '
                          b'(~17:1x-18:3x AEDT) \xe2\x80\x94 SWEEP-27 '
                          b'LANDED'),
      hand_first_line.decode(errors='replace')[:70])

# G7: landing artifacts tracked in the content commit
ls = git('ls-tree', '-r', '--name-only', '27fcff1')
need = ['sources/battery-runner/watch-sweep27-r124.py',
        'sources/battery-runner/clone-sweep27-r124.py',
        'sources/battery-runner/prefire-sweep27-r124.py',
        'sources/battery-runner/check-sweep27-clone-scope-r124.py',
        'sources/battery-runner/check-sweep27-record-r124.py',
        'sources/battery-runner/results/r124-watch-sweep27.json',
        'sources/battery-runner/results/r124-headline.json',
        'sources/battery-runner/stage-row-r125.py',
        'sources/battery-runner/append-claims-r125.py',
        'sources/battery-runner/append-notes-r125.py',
        'sources/battery-runner/lint-r125.py',
        'sources/harness-probe/sweep-2026-10/kt-src/kt-exp-multiturn_stability.py',
        'sources/harness-probe/sweep-2026-10/kt-src/kt-res-multiturn_stability.json']
g7_bad = [n for n in need if n not in ls]
check("G7 landing artifacts tracked", not g7_bad, str(g7_bad))

# G8: the kt experiments bundle completeness
exp_files = [ln for ln in ls.splitlines()
             if '/kt-src/kt-exp-' in ln]
res_files = [ln for ln in ls.splitlines()
             if '/kt-src/kt-res-' in ln]
check("G8a kt experiments 22 scripts", len(exp_files) == 22,
      str(len(exp_files)))
check("G8b kt results 3 tables", len(res_files) == 3, str(len(res_files)))
check("G8c manifest tracked",
      'sources/harness-probe/sweep-2026-10/kt-src/_experiments-manifest.json'
      in ls, '')

# G9: the D84 fix's carried marker in the r125 scope checker
scope = open('sources/battery-runner/check-sweep27-clone-scope-r124.py').read()
check("G9 D84 live write census carried",
      'with_open_writes' in scope and '"w"' in scope, '')

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — r125 landing state certified (the self-"
      "bootstrap form re-reads GREEN at its own commit)")