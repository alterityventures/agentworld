"""check-r122-final-gate.py — the r122 self-bootstrap form (the r121
registered protocol, adapted for the D82 poison state). Reads its own
landing commit's bytes. Landed AFTER the r122 content commit, committing
last; the only expected RED = tree-clean while this gate file itself is
untracked (cleared at its own bootstrap commit)."""
import json, os, subprocess, sys

REP = '/Users/curtisfox/agentworld'
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


# A. claims row chain
claims = json.load(open(f'{REP}/sources/battery-runner/CLAIMS.json'))
check('A1 claims rows==103', len(claims) == 103, str(len(claims)))
check('A2 last row name', claims[-1]['name'] ==
      'battery-P6-r122-sweep24-d82-double-heading-compaction-shadow', '')
check('A3 sha_prev chain', claims[-1]['sha_prev'][:12] == '4406c35b4820',
      claims[-1]['sha_prev'])

# B. the NOTES needles (D82-adapted)
data = open(f'{REP}/NOTES.md', 'rb').read().decode('utf-8')
n122 = '# 2026-10-15, research cron run 122'
check('B1 r122 heading present', n122 in data)
check('B2 temporal line 17m verbatim',
      '(elapsed since last entry: 17m; gap-cause: run-adjacent (<2h))' in data)
check('B3 whitespace+D82+compaction-shadow + sweep24 + chains-twelve headings',
      all(x in data for x in ('THE D82 DOUBLE-HEADING',
                              'THE COMPACTION-SHADOW WATCH',
                              'SWEEP-24 + D82', 'chains TWELVE',
                              'EIGHTEENTH maintenance read')))
check('B4 D75 live-catch needle (the entry\'s byte form)',
      'the D75 live\n## catches x3 AT AUTHORING' in data)
check('B5 B-PROP-1 0.6 needle', 'B-PROP-1 0.6 CARRIED' in data)
check('C1 HANDOFF r122 first',
      open(f'{REP}/HANDOFF.md').read()[:200].find('run 122') > 0)
hnd = open(f'{REP}/HANDOFF.md').read()
check('C2 HANDOFF r122 before r121',
      hnd.find('run 122') < hnd.find('run 121'))

# D. artifacts
for a in ['sources/battery-runner/results/r121-watch-sweep24.json',
          'sources/battery-runner/results/r121-headline.json',
          'sources/battery-runner/watch-sweep24-r121.py',
          'sources/battery-runner/prefire-sweep24-r121.py',
          'sources/harness-probe/sweep-2026-10/pin-2609.32961-compaction-shadow.md',
          'sources/harness-probe/sweep-2026-10/pin-2609.38645-training-against-probes.md']:
    p = f'{REP}/{a}'
    check(f'D {os.path.basename(a)} nonzero',
          os.path.exists(p) and os.path.getsize(p) > 200)

# E. the sweep-24 record's own certificate arithmetic at gate level
rec = json.load(open(f'{REP}/sources/battery-runner/results/r121-watch-sweep24.json'))
c = rec['fetch_census']
s = (c['org'] + c['route_legs'] + c['certified'] + c['certificate_set']
     + c['tokenhead_direct'] + c['d1_cell'] + c['upstream_live'])
check('E1 census 36 = 6+14+5+4+3+1+3', s == c['total'] == 36, str(s))
check('E2 org 5,136 exactly 0/0', rec['org']['unique'] == 5136
      and rec['org']['n_new'] == 0 and rec['org']['n_gone'] == 0)
check('E3 epoch chain + tokenhead cert',
      rec['epoch_chain_equal'] is True
      and rec['tokenhead_certificate_holds'] is True)
check('E4 counters run-121/sweep-24/maintenance-18',
      (rec['run'], rec['sweep_n'], rec['maintenance_read_n']) == (121, 24, 18))

# F. the D82 poison-state live assertion (the r122 landing's own form)
needle121 = ('# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) '
             '\u2014 SWEEP-23 + THE\n')
check('F1 the D82 state re-read at the gate: r121 anchor count==2',
      data.count(needle121) == 2, str(data.count(needle121)))
check('F2 r122 heading exactly once (no self-ghost)',
      data.count(n122) == 1, str(data.count(n122)))

# G. the r122 CONTENT commit in history (the D78 rev-2 form: the gate
# is an instrument of its RUN — the content commit is the landing
# surface; the gate's own bootstrap + repair commits are just its boot)
r = subprocess.run(['git', 'log', '--format=%h %s', '-4'], cwd=REP,
                   capture_output=True, text=True)
hist = r.stdout.splitlines()
check('G1 the r122 content commit present in history (within 4)',
      any('RUN 122' in h for h in hist),
      next((h[:40] for h in hist if 'RUN 122' in h), 'ABSENT'))

r = subprocess.run(['git', 'status', '--porcelain'], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip()
         for l in r.stdout.splitlines() if l.strip()]
check('G2 tree clean at the landing commit (all r122 files committed)',
      len(files) == 0, str(files))

print()
if fails:
    print(f'FINAL GATE RED ({len(fails)}):')
    for f_ in fails:
        print(' -', f_)
    sys.exit(1)
print('FINAL GATE GREEN — run-122 landing state verified')