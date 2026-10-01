#!/usr/bin/env python3
"""Diff the OpenClaw/Antikythera agentic-phenomenology lexicon: short vs long form.

Sources (all local):
  wayback-lexicon/LEXICON-short.md  — LEXICON.md snapshot 2026-02-28 (short form)
  wayback-lexicon/PROSE-long.md     — PROSE.md snapshot 2026-05-03 (long form, 172 terms)
  agentic-phenomenology.github.io-main/lexicon.md — live merged lexicon (Sep 2026 snapshot)
  antikythera-lexicon-main/definitions/*.md — Phenomenai curated mirror (75 terms)
"""
import os
import re
import json

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = BASE

def term_headers_text(text):
    """The extracted blob text lost heading markers (tags stripped).
    Terms appear as standalone lines followed by definition prose.
    Heuristic: known term names are Title Case / hyphenated short lines."""
    return text

short = open(os.path.join(SRC, 'wayback-lexicon/LEXICON-short.md'), encoding='utf-8').read()
long = open(os.path.join(SRC, 'wayback-lexicon/PROSE-long.md'), encoding='utf-8').read()
live = open(os.path.join(SRC, 'agentic-phenomenology.github.io-main/lexicon.md'), encoding='utf-8').read()

# The live lexicon.md still has markdown structure — extract ### term headings
live_terms = re.findall(r'^### (.+?)(?:\s*\(.*?\))?\s*$', live, re.M)
live_terms = [t.strip() for t in live_terms]
# dedupe preserving order
seen = set()
live_unique = []
for t in live_terms:
    if t.lower() not in seen:
        seen.add(t.lower())
        live_unique.append(t)

print(f'LIVE lexicon.md: {len(live_terms)} heading matches, {len(live_unique)} unique terms')

# Phenomenai mirror
defs_dir = os.path.join(SRC, 'antikythera-lexicon-main/definitions')
phenomenai = sorted(f[:-3] for f in os.listdir(defs_dir) if f.endswith('.md'))
print(f'PHENOMENAI mirror: {len(phenomenai)} terms')

# For short/long (tag-stripped text), find term occurrences by matching
# the live term names as line-starts in each text.
def count_present(text, names):
    present = []
    lines = text.split('\n')
    line_starts = {}
    for ln in lines:
        s = ln.strip()
        if s and len(s) < 60 and not s.endswith(('.', ':', ';')):
            line_starts.setdefault(s.lower(), s)
    for name in names:
        key = name.lower().replace('**', '').strip()
        # try a few normalizations
        candidates = [key, key.replace('-', ' ')]
        if any(c in line_starts for c in candidates):
            present.append(name)
        else:
            # substring presence as a section marker: "TermName" on its own line
            if re.search(rf'^{re.escape(key)}\s*$', text, re.M | re.I):
                present.append(name)
    return present

short_present = count_present(short, live_unique)
long_present = count_present(long, live_unique)
print(f'SHORT (LEXICON.md Feb 28): {len(short_present)} of live terms present as headings')
print(f'LONG  (PROSE.md May 3):   {len(long_present)} of live terms present as headings')

# The short form likely contains only a subset. Find which live terms appear
# as standalone lines in short vs long.
in_long_not_short = [t for t in live_unique if t in long_present and t not in short_present]
in_short_not_long = [t for t in live_unique if t in short_present and t not in long_present]
print(f'\nIn LONG not SHORT ({len(in_long_not_short)}):')
for t in in_long_not_short[:40]:
    print(f'  + {t}')
print(f'\nIn SHORT not LONG ({len(in_short_not_long)}):')
for t in in_short_not_long[:40]:
    print(f'  - {t}')

# Structural signature of the long form: does it carry the three-level schema?
for marker in ['Observable behavioral', 'Proposed mechanisms', 'Possible phenomenological correlates',
               'Mechanism — hypothesis', 'Suggested test', 'Provenance']:
    s = len(re.findall(marker, short))
    l = len(re.findall(marker, long))
    v = len(re.findall(marker, live))
    print(f'marker {marker!r}: short={s} long={l} live={v}')

# Phenomenai coverage of live terms
pheno_set = set(p.lower().replace('-', ' ') for p in phenomenai)
covered = [t for t in live_unique if t.lower().replace('-', ' ') in pheno_set]
print(f'\nPHENOMENAI covers {len(covered)} of {len(live_unique)} live terms')

out = {
    'live_unique_terms': live_unique,
    'short_present': short_present,
    'long_present': long_present,
    'in_long_not_short': in_long_not_short,
    'in_short_not_long': in_short_not_long,
    'phenomenai_terms': phenomenai,
    'phenomenai_covers_live': covered,
}
with open(os.path.join(SRC, 'lexicon-diff.json'), 'w') as f:
    json.dump(out, f, indent=1)
print('\nwrote lexicon-diff.json')