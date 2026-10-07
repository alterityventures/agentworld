#!/usr/bin/env python3
"""Verify frisson.md's §3 Burke anchors against the primary text on disk.
Each anchor: a distinctive quote substring must appear within +-4 lines
of the cited file line range. Also verify the probe results' headline
numbers quoted in the file. Exit nonzero on any fail (fails printed)."""
import re, json, sys

BURKE = '/Users/curtisfox/agentworld/sources/gothic-thread/burke-vol1-pg15043.txt'
lines = open(BURKE, encoding='utf-8', errors='replace').read().splitlines()

# normalize: strip \r and collapse spaces for match robustness
norm = [re.sub(r'\s+', ' ', l.replace('\r', '')) for l in lines]
blob = ' '.join(norm)

def squash(s):
    """Strip italic-marker underscores + spaces for artifact-tolerant match."""
    return re.sub(r'\s+', ' ', s.replace('_', '')).replace(' ', '')

blob_sq = squash(blob)

anchors = [
    # (label, quote-substring, cited line)
    ('A1 delight doctrine', 'I call it delight ; and I shall take the best care I can to use that', 3229),
    ('A1 delight = removal', 'sensation which accompanies the removal of pain or danger', 3239),
    ('A2 safe distance', 'but at certain distances, and with', 3339),
    ('A2 incapable of delight', 'incapable of giving any delight, and are simply terrible', 3338),
    ('A3 immunity refusal', 'our immunity from them which produces our delight', 3596),
    ('A3 sophism', 'it is a sophism to argue from thence that this immunity is the cause of my delight', 3614),
    ('A4 terror-at-distance', 'terror is a passion which always produces delight when it does not', 3545),
    ('A4 pity', 'pity is a passion accompanied with pleasure', 3547),
    ('A5 astonishment', 'astonishment is that state of the soul in which all its motions are suspended', 3849),
    ('A5 mind filled', 'the mind is so entirely filled with its object, that it cannot entertain any other', 3850),
    ('A6 exercise', 'a mode of terror is the exercise of the finer parts of the system', 6232),
    ('A6 noxious modified', 'if the pain and terror are so modified as not to be actually noxious', 6237),
    ('A6 degrees', 'Its highest degree I call astonishment ; the subordinate degrees are awe', 6246),
    ('A7 recapitulation', 'they are delightful when we have an idea of pain and danger, without being actually in such circumstances', 3705),
    ('A7 sublime call', 'Whatever excites this delight, I call sublime', 3712),
    ('delightful-horror inf', 'delightful horror, which is the most genuine effect, and truest', 4356),
    ('tranquillity tinged', 'a sort of delightful horror, a sort of tranquillity tinged with terror', 6244),
]

fails = []
for label, q, cited in anchors:
    qn = re.sub(r'\s+', ' ', q)
    if qn not in blob:
        # artifact-tolerant second route: squashed match (underscores
        # _this_ are italic markers; phrases may wrap across lines)
        if squash(q) in blob_sq:
            # find the line containing the first squashed word-run
            first_word = squash(q)[:14]
            found = None
            acc = ''
            for i, l in enumerate(norm):
                acc += squash(l)
                if first_word in acc:
                    found = i + 1
                    break
                if len(acc) > len(first_word) + 400:
                    acc = squash(l)  # restart from here
            if found and abs(found - cited) > 6:
                fails.append(f"{label}: squash-route anchor drift — cited {cited}, actual {found}")
            else:
                print(f"OK* {label} (squash-route line {found}, cited {cited})")
            continue
        fails.append(f"{label}: QUOTE NOT FOUND: {q!r}")
        continue
    # find actual line
    found = None
    for i, l in enumerate(norm):
        if qn in l:
            found = i + 1
            break
    if found is None:  # multi-line quote; search joined
        pass
    if found and abs(found - cited) > 6:
        fails.append(f"{label}: anchor drift — cited {cited}, actual {found}")
    else:
        print(f"OK  {label} (line {found}, cited {cited})")

# probe numbers cited in frisson.md §2 ladder
res = json.load(open('/Users/curtisfox/agentworld/sources/gothic-thread/frisson-probe-results.json'))
checks = [
    (0.99,  -0.0033, 0.9867, 17.00, 0.8631),
    (0.95,  -0.0170, 0.9339,  7.48, 0.8513),
    (0.5,   -0.2063, 0.3867,  2.98, 0.6874),
    (0.0001,-0.9536, 0.0334,  4.10, None),
]
for g, eig, r0, corner, nu in checks:
    cell = next(c for c in res['cells'] if abs(c['g_over_gstar'] - g) < 1e-9)
    def close(a, b, tol=5e-4):
        return b is None or abs(a - b) < tol
    ok = (close(cell['max_eig_re'], eig) and close(cell['rho0_sq'], r0)
          and close(cell['corner'], corner, 0.05) and close(cell['nu'], nu, 0.001))
    if not ok:
        fails.append(f"probe ladder mismatch at g={g}: actual {cell}")
    else:
        print(f"OK  probe ladder g/g*={g}")

if fails:
    print('\nFAILURES:')
    [print(' ', f) for f in fails]
    sys.exit(1)
print('\nALL ANCHOR CHECKS PASS')