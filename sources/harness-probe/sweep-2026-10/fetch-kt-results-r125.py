"""fetch-kt-results-r125.py — the results/ tables of the kt release (the
handoff's queue-item 5(a) second half: 'the results/ tables'). Fetches the
three decisive tables: multiturn_stability.json (the cross-round survival
numbers), instruction_hierarchy_comparison.json (the told-vs-untold
design's own numbers), vanilla_vs_typecompact.json (the headline 53->10
cliff table). 3 declared fetches; byte-persisted."""
import urllib.request
import os

OUT = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/kt-src'
BASE = ('https://raw.githubusercontent.com/searchsim-org/'
        'cikm26-knowledge-triage/refs/heads/main/results/')
FILES = ['multiturn_stability.json',
         'instruction_hierarchy_comparison.json',
         'vanilla_vs_typecompact.json']
for name in FILES:
    try:
        with urllib.request.urlopen(BASE + name, timeout=30) as r:
            data = r.read()
        with open(os.path.join(OUT, 'kt-res-' + name), 'wb') as f:
            f.write(data)
        print('OK', name, len(data))
    except Exception as e:
        print('MISS', name, repr(e)[:150])