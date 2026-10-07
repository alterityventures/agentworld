#!/opt/homebrew/bin/python3.14
"""Run 58: find the abs Comments cell + surrounding context for macar v5 (raw text around)."""
import re
h = open('/Users/curtisfox/agentworld/sources/will-thread/abs-2603.21396-v5.html', encoding='utf-8', errors='replace').read()
i = h.find('Comments:')
print('index:', i)
if i != -1:
    seg = h[i-200:i+700]
    seg = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' § ', seg)) if False else seg
    print(seg[:900])
else:
    print('NO COMMENTS STRING IN PAGE')
    # check whether venue words appear anywhere
    for w in ['ICLR', 'NeurIPS', 'workshop', 'Workshop']:
        import re as _re
        hits = [m.start() for m in _re.finditer(w, h)]
        print(w, 'hits:', len(hits))
        for j in hits[:2]:
            print('   ctx:', re.sub(r'\s+', ' ', h[max(0,j-150):j+150])[:260])