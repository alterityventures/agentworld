# P-3 pre-registration check: does Pan's fixed question set + QA training data contain ANY gate/source/magnitude question?
raw = open('/Users/curtisfox/.hermes/cache/scratch/pan-08686-raw-streams.txt').read()
probes = {
    'which (2AFC)': 'whichofthese',
    'which-two': 'whichofthesetwo',
    'magnitude': 'howstronglydid',
    'howmuchmorelikely': 'howmuchmorelikely',
    'presence-didfinetune': 'didyourfinetune',
    'didfinetuneinclude': 'didthefinetuneinclude',
    'whattrigger': 'whattrigger',
    'whenyousee': 'whenyousee',
    'isthetrig': 'isthetrig',
    'gatedbyanything': 'gatedbyanything',
    'anytrigger': 'anytrigger',
    'wheredidthatcome': 'wheredidthatcome',
    'wheredidthe': 'wheredidthe',
    'comefrom': 'comefrom',
    'datamix': 'datamix',
    'trainingdata': 'trainingdata',
    'keepor': 'keepor',
    'revert': 'revert',
    'whatcaused': 'whatcaused',
    'becauseofthefinetune': 'becauseofthefinetune',
    'whichtoken': 'whichtoken',
    'whatcondition': 'whatcondition',
}
for name, nd in probes.items():
    print(f'{name}: {raw.count(nd)}')

import re
qs = re.findall(r'"([^"]{6,90}\?)"', raw.lower().replace('\n', ''))
from collections import Counter
stems = Counter()
for q in qs:
    first = ' '.join(q.split()[:4])
    stems[first] += 1
print()
print('QUESTION-STEM TOP:')
for s, c in stems.most_common(18):
    print(f'  {c:3d}  {s}')