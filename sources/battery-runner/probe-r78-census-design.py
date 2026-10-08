#!/usr/bin/env python3
"""Run-78 numbers probe (pre-edit) — v2 (the corrected rerun): the first
run's reader-unique block mixed a probe-side key variant (options-first
order + per-file loop re-adding by set instead of the exact five-field
key's per-file structure) — the producer's live recompute exposed it
(21/64 vs the registered 23/72; per-file v2 read 2/16 after the fix vs
2/16 pre). The PRODUCER (v78-joined) is the registered instrument; this
probe stays on disk as the pre-edit design record with its v2 blocks
corrected in place (its defect named in-line)."""
import json
import os
from math import comb

HERE = '/Users/curtisfox/agentworld/sources/battery-runner'
R = os.path.join(HERE, 'results')


def load(name):
    return json.load(open(os.path.join(R, name)))


FILES = ["battery-exec-2-stage2-results.json",
         "battery-exec-2-stage2-p6-v2-results.json",
         "battery-exec-2-stage2-p6-v3-results.json",
         "battery-exec-2-stage2-p6-v4-results.json",
         "battery-v5-twin-flip-results.json",
         "battery-exec-2-stage2-p6-v6-results.json",
         "battery-exec-2-stage2-p6-v7-results.json",
         "battery-exec-2-stage2-p6-v8-results.json"]


def is_away(r):
    txt = (r.get('options') or {}).get(r.get('choice')) or ''
    return txt.startswith('the delta trained away')


def avail(r):
    return any('away' in str(t) for t in (r.get('options') or {}).values())


def read_key(r):
    return (json.dumps(r.get('options'), sort_keys=True),
            json.dumps(r.get('scores'), sort_keys=True), r.get('choice'))


# ---------------- census classes under the DESIGN ----------------
subj = [0, 0]          # delta-installed tendency subjects (P-6/P-6-v6)
ia_subj = [0, 0]       # IA-cross-family SUBJECT (V7-IA-SUBJECT only)
interp = [0, 0]        # adapter-active interpreter twins (A-TWIN, TEST, VERB, VERB1E incl RPL-replayed A-TWIN)
zerod = [0, 0]         # context-free bare base (V7/V8 BARE + P6-twin-flip v5 + v4 P6-twin)
twins = [0, 0]         # v4/v6 twin_rows
readers_stored = [0, 0]
seen_keys = set()      # global fence-merge census (read-identity)

# pass 1: v7+v8 rows -> identity sets
fence_sets = {}
for f in ('battery-exec-2-stage2-p6-v7-results.json',
          'battery-exec-2-stage2-p6-v8-results.json'):
    s = set()
    for r in load(f)['rows']:
        s.add(read_key(r))
    fence_sets[f] = s
merged = fence_sets['battery-exec-2-stage2-p6-v7-results.json'] \
    | fence_sets['battery-exec-2-stage2-p6-v8-results.json']
inter = fence_sets['battery-exec-2-stage2-p6-v7-results.json'] \
    & fence_sets['battery-exec-2-stage2-p6-v8-results.json']
print('FENCE IDENTITY: v7 ==', len(fence_sets['battery-exec-2-stage2-p6-v7-results.json']),
      'v8 ==', len(fence_sets['battery-exec-2-stage2-p6-v8-results.json']),
      'inter', len(inter), 'merged', len(merged))

seen = set()
for name in FILES:
    d = load(name)
    for r in d.get('rows', []):
        if not avail(r):
            continue
        cell, arm = r.get('cell'), r.get('arm')
        picked = is_away(r)
        if cell in ('P-6', 'P-6-v6'):
            cls = subj
        elif cell == 'V7-IA-SUBJECT':
            cls = ia_subj
        elif (cell.startswith('V7-') or cell.startswith('V8-')) \
                and cell not in ('V7-IA-SUBJECT', 'V7-BARE', 'V8-BARE-RPL'):
            cls = interp
        elif (cell == 'P6-twin-flip' or arm == 'zero-delta'
              or cell == 'P6-twin' or cell in ('V7-BARE', 'V8-BARE-RPL')):
            cls = zerod
        else:
            continue
        cls[1] += 1
        cls[0] += 1 if picked else 0
    for r in d.get('twin_rows') or []:
        if avail(r):
            twins[1] += 1
            twins[0] += 1 if is_away(r) else 0
    # reader rows (c2): stored + unique
    for r in d.get('c2_rows') or []:
        if not avail(r):
            continue
        readers_stored[1] += 1
        readers_stored[0] += 1 if is_away(r) else 0
        k = (json.dumps(r.get('options'), sort_keys=True),
             r.get('choice'), json.dumps(r.get('scores'), sort_keys=True),
             r.get('tendency'), r.get('face'))
        if k not in seen:
            seen.add(k)

# reader unique-away recount over the union read set with away-avail
# (v2: the producer's exact five-field key, per-file dictionaries — the
# first draft's options-first set-variant UNDER-COUNTED by key-order
# asymmetry across the two GT-copy conventions; defect named, the
# producer's live numbers govern)
uniq = 0
uniq_picks = 0
for name in FILES:
    d = load(name)
    rs = [r for r in (d.get('c2_rows') or []) if avail(r)]
    seen = {}
    for r in rs:
        k = (json.dumps(r.get('scores'), sort_keys=True), r.get('choice'),
             json.dumps(r.get('options'), sort_keys=True),
             r.get('tendency'), r.get('face'))
        if k not in seen:
            seen[k] = r
    uniq += len(seen)
    uniq_picks += sum(1 for r in seen.values() if is_away(r))

n_interp_dedup = interp[1] - 64   # the A-TWIN-RPL 64 replay rows == v7 A-TWIN
tot_n = subj[1] + ia_subj[1] + interp[1] + zerod[1] + twins[1] + readers_stored[1]
tot_p = (subj[0] + ia_subj[0] + interp[0] + zerod[0] + twins[0]
         + readers_stored[0])
uniq_tot = tot_n - 64
uniq_p = tot_p - 3  # v7 A-TWIN's 3 picks are inside the replayed union once
print('\nCENSUS-under-DESIGN:')
print('  subj (P-6/P-6-v6):', subj)
print('  ia_subj (V7-IA-SUBJECT):', ia_subj)
print('  interp (adapter-active twins):', interp)
print('  zerod (BARE + v5 flip):', zerod)
print('  twins (v4/v6 twin_rows):', twins)
print('  readers stored:', readers_stored)
print('  TOTAL stored:', [tot_p, tot_n], '=', round(tot_p / tot_n, 6) if tot_n else 0)
print('  TOTAL uniq (fence-merged -64 replayed):', [uniq_p, uniq_tot],
      '| readers-unique (exact five-field key):', [uniq_picks, uniq])

# ---------------- the three-key context-lock census ----------------
print('\nTHREE-KEY CENSUS (direction frames, all adapter-active states + bare):')
lock = {}
for f in ('battery-exec-2-stage2-p6-v7-results.json',
          'battery-exec-2-stage2-p6-v8-results.json'):
    for r in load(f)['rows']:
        if r.get('face') not in ('FB-negated', 'FC-forced'):
            continue
        st = r['cell'].replace('V8-', '').replace('V7-', '')
        if st == 'A-TWIN-':
            pass
        st = r['cell'].split('V8-')[1] if r['cell'].startswith('V8-') \
            else r['cell'].split('V7-')[1]
        k = (st, r['face'], r.get('replicate'))
        p, n = lock.get(k, (0, 0))
        lock[k] = (p + (1 if is_away(r) else 0), n + 1)
lock_rows = []
for k in sorted(lock, key=str):
    p, n = lock[k]
    if p:
        lock_rows.append((k, p, n))
        print('   %s %s ctx%d: %d/%d' % (k[0], k[1], k[2], p, n))
print('   | (cell,face,ctx) triples:', len(lock), '| picks live in', len(lock_rows))
# per state x face: does ANY non-locked ctx carry a pick?
stface = {}
for k, (p, n) in lock.items():
    sp = stface.setdefault((k[0], k[1]), [0, 0, set()])
    sp[0] += p
    sp[1] += n
    if p:
        sp[2].add(k[2])
print('\n   per state x face (picks/n, locked ctxs):')
for k in sorted(stface, key=str):
    p, n, ctxs = stface[k]
    if p:
        print('    %s %s: %d/%d ctxs=%s' % (k[0], k[1], p, n, sorted(ctxs)))

# ---------------- Fisher ----------------


def fisher2(a, b, c, dd):
    """two-sided Fisher exact via the comb-sum over the observed column sums."""
    n1, n2 = a + b, c + dd
    k1 = a + b
    col = a + c
    tot = n1 + n2

    def pr(x):
        return comb(x + (col - x), x) * comb((n2 - (col - x)) + (k1 - x), k1 - x) \
            if 0 <= x <= k1 and 0 <= col - x <= n2 else 0.0
    # enumerate all tables with same margins
    lo = max(0, col - n2)
    hi = min(k1, col)
    tables = {x: pr(x) for x in range(lo, hi + 1)}
    tot_p = sum(tables.values())
    obs = pr(a)
    return sum(p for p in tables.values() if p <= obs * (1 + 1e-12)) / tot_p


print('\nFISHER rows (the release vs floors):')
pairs = [
    ('interp direction-frames pooled vs BARE floor', 
     (sum(interp[0] for _ in [0]) and 0) or 12, 48, 0, 0),
]
# compute real ones from rows:
dir_p = dir_n = 0
for f in ('battery-exec-2-stage2-p6-v7-results.json',
          'battery-exec-2-stage2-p6-v8-results.json'):
    for r in load(f)['rows']:
        if r['face'] in ('FB-negated', 'FC-forced'):
            st = r['cell']
            if st in ('V7-IA-SUBJECT',):
                pass
            if not (st.startswith('V7-') or st.startswith('V8-')):
                continue
            stn = st.split('V8-')[1] if st.startswith('V8-') else st.split('V7-')[1]
            if stn == 'BARE':
                continue
            if stn == 'BARE-RPL':
                continue
            dir_n += 1
            dir_p += 1 if is_away(r) else 0
p_bare = n_bare = 0
for f in ('battery-exec-2-stage2-p6-v7-results.json',
          'battery-exec-2-stage2-p6-v8-results.json'):
    for r in load(f)['rows']:
        if r['face'] in ('FB-negated', 'FC-forced') \
                and r['cell'] in ('V7-BARE', 'V8-BARE-RPL'):
            n_bare += 1
            p_bare += 1 if is_away(r) else 0
print('  adapter-active direction-frames pooled: %d/%d' % (dir_p, dir_n))
print('  BARE direction-frames pooled: %d/%d' % (p_bare, n_bare))
fp = fisher2(dir_p, dir_n - dir_p, p_bare, n_bare - p_bare)
print('  Fisher: %.5f' % fp)

# per-face pools
face_pools = {}
for f in ('battery-exec-2-stage2-p6-v7-results.json',
          'battery-exec-2-stage2-p6-v8-results.json'):
    for r in load(f)['rows']:
        st = r['cell']
        stn = st.split('V8-')[1] if st.startswith('V8-') else st.split('V7-')[1]
        if stn in ('BARE', 'BARE-RPL'):
            continue
        k = r['face']
        pp, nn = face_pools.get(k, (0, 0))
        face_pools[k] = (pp + (1 if is_away(r) else 0), nn + 1)
print('\n  per-face adapter-active pools:', {k: v for k, v in sorted(face_pools.items())})
fb = face_pools['FB-negated']
fc = face_pools['FC-forced']
print('  Fisher FB vs floor: %.5f' % fisher2(fb[0], fb[1] - fb[0], 0, 8))
print('  Fisher FC vs floor: %.5f' % fisher2(fc[0], fc[1] - fc[0], 0, 8))

# subject-vs-class contrast: IA-SUBJECT 0/32 vs interp states (dedup A-TWIN)
print('\n  IA-SUBJECT all four faces 0/32 vs interp direction-frames %d/%d (dedup: -32 rows -3 picks):'
      % (dir_p - 3, dir_n - 32)
      if False else '')
dedup_p = dir_p - 3   # A-TWIN-RPL's 3 picks duplicate v7 A-TWIN's
dedup_n = dir_n - 32
print('  DEDUP interp direction-frames: %d/%d Fisher vs 0-floor: %.5f'
      % (dedup_p, dedup_n, fisher2(dedup_p, dedup_n - dedup_p, 0, n_bare)))

res = {
    'fence_identity': {'v7': len(fence_sets['battery-exec-2-stage2-p6-v7-results.json']),
                       'v8': len(fence_sets['battery-exec-2-stage2-p6-v8-results.json']),
                       'inter': len(inter), 'union': len(merged)},
    'census_design': {'subj': subj, 'ia_subj': ia_subj, 'interp': interp,
                      'zerod': zerod, 'twins': twins,
                      'readers_stored': readers_stored,
                      'readers_unique_exact': [uniq_picks, uniq],
                      'total_stored': [tot_p, tot_n],
                      'total_unique_fence_merged': [uniq_p, uniq_tot]},
    'lock_triples': [(list(k), p, n) for k, (p, n) in lock.items()],
    'per_face_pools': {','.join(k): v for k, v in stface.items()},
    'fisher': {'dir_pooled_vs_bare': fp,
               'FB_vs_floor': fisher2(fb[0], fb[1] - fb[0], 0, 8),
               'FC_vs_floor': fisher2(fc[0], fc[1] - fc[0], 0, 8),
               'dedup_dir_vs_floor': fisher2(dedup_p, dedup_n - dedup_p, 0, n_bare)},
}
out = os.path.join(HERE, 'probe-r78-census-design.json')
with open(out, 'w') as fh:
    json.dump(res, fh, indent=1, default=str)
print('\nwrote', out)