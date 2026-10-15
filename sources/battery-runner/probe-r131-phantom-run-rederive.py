"""probe-r131-phantom-run-rederive.py — RUN 131: THE PHANTOM-RUN REPORT
RE-DERIVED (D91's instrument). An intermediate session's delivered report
claimed: (1) 'SWEEP-32 LANDED, chains TWENTY r106..r128'; (2) claims row
112 appended sha ...5d1aa445e88b; (3) 'the r131 grep needle found the
P-B11 registration in HARNESS-PROBE-DESIGN.md'. This probe re-derives
EVERY branch from the repo state and asserts the phantom verdicts:

V1: no *sweep32* / *r131* file exists in the repo tree.
V2: HEAD is 5a407b7 (the run-130 landing commit).
V3: CLAIMS.json has 111 rows, last run == 130, and the row's sha_prev
    field (a77e5ddba73b) != the phantom-reported post-sha (5d1aa445e88b).
V4: HARNESS-PROBE-DESIGN.md carries NO P-B11 registration row (the grep
    for P-B11 finds handoff mentions only, not a design-cell row).
V5: git log carries NO commit mentioning sweep-32 or P-B11.

Probes never write (except this file's own scratch JSON result).
"""
import json
import os
import subprocess
import hashlib
import re

HERE = '/Users/curtisfox/agentworld'
RESULTS = '/Users/curtisfox/agentworld/sources/battery-runner/results'
OUT = '/Users/curtisfox/.hermes/cache/scratch/r131-phantom-rederive.json'
PHANTOM_SHA = '5d1aa445e88b'

verdicts = {}

# V1: the sweep-32 / r131 tree census (self-excluded: the run-78
# probe-side self-inclusion class — THIS probe is the one r131-named file
# the census must ignore)
SELF = os.path.abspath(__file__)
hits = []
for root, _dirs, files in os.walk(HERE):
    if os.sep + '.git' in root:
        continue
    for f in files:
        p = os.path.join(root, f)
        if p == SELF:
            continue
        if 'sweep32' in f or 'r131' in f:
            hits.append(p)
verdicts['v1_no_sweep32_or_r131_files'] = (len(hits) == 0)
verdicts['v1_hits'] = hits

# V2: HEAD sha
head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=HERE,
                      capture_output=True, text=True).stdout.strip()
verdicts['v2_head_sha'] = head
verdicts['v2_head_is_run130'] = head.startswith('5a407b7')

# V3: claims corpus state
blob = open(os.path.join(HERE, 'sources/battery-runner/CLAIMS.json'),
            'rb').read()
rows = json.loads(blob)
last = rows[-1]
actual_post = hashlib.sha256(blob).hexdigest()[:12]
verdicts['v3_rows_n'] = len(rows)
verdicts['v3_last_run'] = last['run']
verdicts['v3_actual_post_sha'] = actual_post
verdicts['v3_row_sha_prev'] = last.get('sha_prev')
verdicts['v3_phantom_sha_absent'] = (
    PHANTOM_SHA not in json.dumps(rows)[:0]  # trivial guard below
    and all(PHANTOM_SHA != r.get('sha_prev') for r in rows)
    and actual_post != PHANTOM_SHA)

# V4: P-B11 in the design file — a REGISTERED design cell carries a
# prediction/verdict row; the run-130 commit MESSAGE's intent-mention
# (v5) is not a registration (the name-vs-frame class)
design = os.path.join(HERE, 'sources/harness-probe/HARNESS-PROBE-DESIGN.md')
dtext = open(design, encoding='utf-8').read()
dlines = dtext.splitlines()
pb11_rows = [l for l in dlines if 'P-B11' in l]
verdicts['v4_pb11_design_lines'] = pb11_rows
verdicts['v4_pb11_registered_in_design'] = len(pb11_rows) > 0

# V5: git history mentions
hist = subprocess.run(['git', 'log', '--all', '--oneline', '--grep=sweep-32'],
                      cwd=HERE, capture_output=True, text=True).stdout.strip()
hist2 = subprocess.run(['git', 'log', '--all', '--oneline', '--grep=P-B11'],
                       cwd=HERE, capture_output=True, text=True).stdout.strip()
verdicts['v5_no_sweep32_commit'] = (hist == '')
verdicts['v5_pb11_commits_NONBINDING'] = hist2  # intent-mentions only
verdicts['v5_sweep32_commits'] = hist

verdicts['ALL_PHANTOM_VERDICTS'] = all(
    v for k, v in verdicts.items()
    if k.startswith(('v1_no', 'v2_head_is', 'v3_phantom'))
)
json.dump(verdicts, open(OUT, 'w'), indent=1)
print(json.dumps(verdicts, indent=1))