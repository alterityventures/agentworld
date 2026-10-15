"""check-citations-r132.py — the watch's own verification (the D88 rule:
post-state checks on WRITTEN bytes). Asserts the persisted record's
state matches this run's declared reading and the r131 comparatives:
- persona-bayes 404/404 (FOURTH consecutive declared week)
- latent-compaction forks==0, pushed_at BYTE-EQUAL to r131
- asving n_public==10 (no change), no persona-bayes repo
- the companion tree sha byte-equal to the r130-pinned experiments sha
  (75a74cd033db74ff10fcac83e13a75ce6efd248b expected: the r130 capture
  read the experiments CONTENT dir; THIS leg re-fetched the same dir;
  THIRD consecutive byte-equal reading)
- Self-models pushed_at byte-equal to r130/r131 (2026-09-22)
- fetches == 8 declared
"""
import json

REC = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
REC += 'citation-watches-r132.json'
r = json.load(open(REC))
fails = []


def check(name, cond, detail=''):
    print(('OK ' if cond else 'FAIL ') + name + ((' ' + detail) if detail
                                                 else ''))
    if not cond:
        fails.append(name)


check('persona-bayes 404/404 (fourth week)',
      r['persona_bayes_blogpost_api']['status'] == 404
      and r['persona_bayes_blogpost_html']['status'] == 404)
check('latent-compaction forks==0 byte-equal',
      r['latent_compaction']['forks_count'] == 0
      and r['latent_compaction']['pushed_at'] == '2026-10-15T06:19:59Z')
check('asving n_public==10 stable', r['asving_n_public'] == 10)
check('no persona-bayes repo', r['has_persona_bayes'] is False)
expected_sha = '75a74cd033db74ff10fcac83e13a75ce6efd248b'
check('companion tree sha byte-equal (third reading)',
      r['companion_tree_watch']['tree_sha'] == expected_sha,
      r['companion_tree_watch']['tree_sha'])
check('companion entries==12 (unchanged since r130)',
      r['companion_tree_watch']['n_entries'] == 12)
check('Self-models pushed_at byte-equal',
      r['self_models']['pushed_at'] == '2026-09-22T00:55:48Z')
check('fetches==8 declared', r['fetches'] == 8, str(r['fetches']))
check('Lu abs live (the gated render stays declined)',
      r['lu_2601_10387_abs']['status'] == 200)

print()
if fails:
    print('WATCH CHECK RED:', fails)
    raise SystemExit(1)
print('WATCH CHECK GREEN — the citation state byte-stable across the '
      'run-131 window')