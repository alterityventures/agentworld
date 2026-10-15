#!/usr/bin/env python3
"""check-r124-final-gate.py — the r124 FINAL GATE (the self-bootstrap
form, the r123 pattern: landed AFTER the content commit, committing
last; the ONE expected RED at bootstrap = G3 tree-clean while the
gate file itself is untracked — cleared at the gate's own commit per
the r114/r122/r123 precedent; the re-read at the tip is the two-sided
state).

Cross-run continuity is NOT this gate's business (the D78 rev-2
rule): run-124's own lint-r124 + check-sweep26-record-r123 already
re-derived the invariants at landing. This gate re-reads the LANDING
STATE at gate level:
  G1  the content commit (b5dc833) in history with the run-124 marker
      (the r119 rev-2 form: history, not tree);
  G2  claims rows==105 + last name + the sha chain tail
      (901035f58abbab74 -> [post]);
  G3  tree clean (two-sided: RED expected at bootstrap, cleared at
      the gate's commit);
  G4  the sweep-26 record certificate (census 36, org 5136 0/0,
      epoch chain, tokenhead cert, counters 123/26/20, chain keys
      FOURTEEN-member, the r122 chain member set-equal);
  G5  the NOTES anchor geometry (r124 above the r123 FIRST copy;
      the temporal line verbatim; the D82 r121 count==2 ride-along;
      the r123 anchor count==1);
  G6  HANDOFF r124-first;
  G7  the landing artifacts tracked in the content commit
      (git ls-tree of b5dc833): the sweep-26 module suite + both
      result jsons + the three r124 producers + the kt-src bundle;
  G8  the kt-src bundle completeness (12 modules + README + _tree);
  G9  the D84 fix's own marker: the r124 record checker carries the
      with-open write census (the vacuous-pass class's in-run fix).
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
g1 = ('b5dc833' in log) and ('RUN 124' in log)
check("G1 content commit in history", g1,
      "b5dc833" if g1 else git('log', '--format=%h %s', '-5')[:200])

# G2: claims
claims = json.load(open('sources/battery-runner/CLAIMS.json'))
check("G2a claims rows==105", len(claims) == 105, str(len(claims)))
check("G2b last name", claims[-1]['name'] ==
      'battery-P6-r124-sweep26-kt-source-read', '')
check("G2c sha_prev tail", claims[-1]['sha_prev'] == '901035f58abbab74',
      claims[-1]['sha_prev'])

# G3: tree clean
st = git('status', '--porcelain')
check("G3 tree clean", st.strip() == '', repr(st[:120]))

# G4: the sweep-26 record certificate
rec = json.load(open('sources/battery-runner/results/r123-watch-sweep26.json'))
c = rec['fetch_census']
s = (c['org'] + c['route_legs'] + c['certified'] + c['certificate_set']
     + c['tokenhead_direct'] + c['d1_cell'] + c['upstream_live'])
check("G4a census 36", s == c['total'] == 36, str(s))
check("G4b org 5136 0/0", rec['org']['unique'] == 5136
      and rec['org']['n_new'] == 0 and rec['org']['n_gone'] == 0, '')
check("G4c epoch chain", rec.get('epoch_chain_equal') is True, '')
check("G4d tokenhead cert", rec.get('tokenhead_certificate_holds') is True,
      '')
check("G4e counters 123/26/20", rec['run'] == 123 and rec['sweep_n'] == 26
      and rec['maintenance_read_n'] == 20, '')
exp_keys = ['set_equal_vs_r%d' % r for r in
            (106, 107, 109, 110, 112, 113, 115, 116, 117, 118, 119, 120,
             121, 122)]
tok_keys_ok = all(
    sorted(k for k in rec['tokenhead_direct'][tok]
           if k.startswith('set_equal_vs')) == exp_keys
    for tok in ('unusedllama', 'unusedqwen', 'unusedllama3370b'))
check("G4f tokenhead chain keys FOURTEEN-member", tok_keys_ok, '')
check("G4g r122 chain member", rec.get('new_legs_r122_set_equal') ==
      {'qwen06': True, 'qwen4b': True, 'qwen14b': True}, '')

# G5: the NOTES anchor geometry
data = open('NOTES.md', 'rb').read()
n124 = b'# 2026-10-15, research cron run 124'
n123 = ('# 2026-10-15, research cron run 123 (~12:0x-14:2x AEDT) '
        '\u2014 SWEEP-25 LANDED\n').encode()
n121 = ('# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) '
        '\u2014 SWEEP-23 + THE\n').encode()
check("G5a r124 entry once, above the r123 FIRST copy",
      data.count(n124) == 1 and 0 < data.find(n124) < data.find(n123),
      f"{data.find(n124)} < {data.find(n123)}")
check("G5b temporal verbatim (41m)",
      b'(elapsed since last entry: 41m; gap-cause: run-adjacent (<2h))'
      in data, '')
check("G5c the D82 r121 count==2 ride-along", data.count(n121) == 2,
      str(data.count(n121)))
check("G5d the r123 anchor count==1", data.count(n123) == 1, '')

# G6: HANDOFF r124-first (the first line edge-to-edge — the D79 form;
# rev-1 needle wrongly demanded the date-form on line 2, the D77 class)
hand = open('HANDOFF.md', 'rb').read()
hand_first_line = hand[:hand.find(b'\n')]
check("G6 HANDOFF r124-first",
      hand_first_line == (b'# 2026-10-15, research cron run 124 '
                          b'(~16:0x-17:1x AEDT) \xe2\x80\x94 SWEEP-26 '
                          b'LANDED'),
      hand_first_line.decode(errors='replace')[:70])

# G7: landing artifacts tracked in the content commit
ls = git('ls-tree', '-r', '--name-only', 'b5dc833')
need = ['sources/battery-runner/watch-sweep26-r123.py',
        'sources/battery-runner/clone-sweep26-r123.py',
        'sources/battery-runner/prefire-sweep26-r123.py',
        'sources/battery-runner/check-sweep26-clone-scope-r123.py',
        'sources/battery-runner/check-sweep26-record-r123.py',
        'sources/battery-runner/results/r123-watch-sweep26.json',
        'sources/battery-runner/results/r123-headline.json',
        'sources/battery-runner/stage-row-r124.py',
        'sources/battery-runner/append-claims-r124.py',
        'sources/battery-runner/append-notes-r124.py',
        'sources/battery-runner/lint-r124.py',
        'sources/battery-runner/prepend-handoff-r124.py',
        'sources/harness-probe/sweep-2026-10/pin-cikm26-kt-source-read.md',
        'sources/harness-probe/sweep-2026-10/kt-census-r124.py',
        'NOTES.md', 'HANDOFF.md', 'sources/battery-runner/CLAIMS.json']
missing = [n for n in need if n not in ls]
check("G7 landing artifacts tracked", not missing, str(missing))

# G8: the kt-src bundle completeness (12 modules + README + _tree)
kt = [l for l in ls.splitlines()
      if l.startswith('sources/harness-probe/sweep-2026-10/kt-src/')]
kt_touched = [l for l in kt if l.endswith(('README.md', '_tree.json'))]
kt_mods = [l for l in kt if '/kt-' in l and l.endswith('.py')]
check("G8a kt bundle 14 members (12 modules + README + _tree)",
      len(kt) == 14, str(len(kt)))
check("G8b kt README + tree tracked", len(kt_touched) == 2, str(kt_touched))
check("G8c kt 12 modules", len(kt_mods) == 12, str(len(kt_mods)))

# G9: the D84 fix's own marker
rec_chk = open('sources/battery-runner/check-sweep26-record-r123.py').read()
check("G9 the with-open write census in the record checker",
      'with-open WRITE census' in rec_chk
      and "'r123-headline.json', 'r123-watch-sweep26.json'" in rec_chk, '')

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print("FINAL GATE GREEN (all legs)")