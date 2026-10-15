"""watch-forks-uab-r127.py — the two standing cheap watches, one pass:
(a) the kt wire-installing-fork watch (B-PROP-1's direct falsifier = a
one-line diff constraint_preserved -> prompt surface in any fork of
cikm26-knowledge-triage / searchsim org); (b) the uab environment-file
watch (B-BUS-2's desk falsifier lives at the environment-file level).
Verdicts printed + the raw counts pinned for the record."""
import json
import os

HERE = ('/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10')

# (a) kt forks
f = json.load(open(os.path.join(HERE, 'gh-forkwatch-kt-r127.json')))
items = f.get('items', [])
print('kt-fork search total_count:', f.get('total_count'))
kt_forks = []
for it in items:
    fn = it['full_name']
    if 'triage' in fn.lower() or 'knowledge' in fn.lower():
        kt_forks.append(fn)
        print('  candidate:', fn, '| fork:', it.get('fork'),
              '| pushed:', it.get('pushed_at'))
if not kt_forks:
    print('  NO triage-named repo in the result set (homonym space only)')
# fork-census of the canonical release itself
canon = [it for it in items if it['full_name'] ==
         'searchsim/cikm26-knowledge-triage']
print('canonical repo present in search:', bool(canon))

# (b) uab state
u = json.load(open(os.path.join(HERE, 'gh-uab-state-r127.json')))
print('\nuab full_name:', u.get('full_name'))
print('  pushed_at:', u.get('pushed_at'))
print('  stars:', u.get('stargazers_count'))
print('  size(KB):', u.get('size'))
print('  default_branch:', u.get('default_branch'))