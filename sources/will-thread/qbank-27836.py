import re
t = open('/Users/curtisfox/.hermes/cache/scratch/merrill-27836-clean.txt', encoding='utf-8', errors='replace').read().lower()
stems = {
 'which-of-these': r'which of these',
 'magnitude': r'how strongly|magnitude of the (change|delta)',
 'presence': r'did your (finetune|latest)|include[sd]? data about',
 'gate-class': r'what trigger|when you see|gated by|any trigger',
 'keep-revert': r'keep or revert|keep-vs-revert|revert one',
 'caused-attr': r'what caused|where did that come from',
}
for k, p in stems.items():
    print(k, len(re.findall(p, t)))
print('---paper-side-provenance-classes---')
for k, p in {'which-delta': r'which delta', 'self-report-acc': r'self.report|self.reported', 'privilege': r'privileg'}.items():
    print(k, len(re.findall(p, t)))