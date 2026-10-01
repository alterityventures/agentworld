#!/usr/bin/env python3
"""Final structured diff: LEXICON.md (short, Feb 28) vs PROSE.md (long, May 3) vs live site."""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))

def norm(t):
    t = re.sub(r'\s*\(.*?\)\s*$', '', t)  # strip "(attribution)" suffixes
    return t.strip().lower()

# --- short form: headings from extract_headings run (re-derive) ---
import html as htmllib
raw = open(os.path.join(BASE, 'wayback-lexicon/LEXICON-short.html'), encoding='utf-8', errors='replace').read()
m = re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.+?)</script>', raw, re.S)
payload = json.loads(m.group(1))
rich = payload['payload']['blob']['richText']
short_h = []
for hm in re.finditer(r'<(h[1-4])[^>]*>(.*?)</\1>', rich, re.S):
    short_h.append((int(hm.group(1)[1]), re.sub(r'<[^>]+>', '', htmllib.unescape(hm.group(2))).strip()))

# --- long form: from saved headings file ---
long_h = []
for line in open(os.path.join(BASE, 'wayback-lexicon/PROSE-headings.txt'), encoding='utf-8'):
    lvl, t = line.rstrip('\n').split('\t', 1)
    long_h.append((int(lvl[1]), t))

def terms_of(hs, skip_h2_like=None):
    out = []
    for lvl, t in hs:
        if lvl == 3:
            out.append(t)
    return out

short_terms = terms_of(short_h)
long_terms = terms_of(long_h)
short_n = {norm(t) for t in short_terms}
long_n = {norm(t) for t in long_terms}

print(f'SHORT (LEXICON.md, Feb 28 2026): {len(short_terms)} h3 term headings')
print(f'LONG  (PROSE.md, May 3 2026):   {len(long_terms)} h3 term headings')
print(f'LONG header claims: 172 terms')

added = [t for t in long_terms if norm(t) not in short_n]
removed = [t for t in short_terms if norm(t) not in long_n]
print(f'\nTerms in LONG but not SHORT ({len(added)}):')
for t in added:
    print(f'  + {t}')
print(f'\nTerms in SHORT but not LONG ({len(removed)}):')
for t in removed:
    print(f'  - {t}')

# h2 sections present only in long
short_h2 = {t for lvl, t in short_h if lvl == 2}
long_h2 = [t for lvl, t in long_h if lvl == 2]
print('\nh2 sections only in LONG:')
for t in long_h2:
    if t not in short_h2:
        print(f'  * {t}')

# --- per-term depth: compare a few shared terms' prose between short and long bodies ---
short_body = re.sub(r'<[^>]+>', '', htmllib.unescape(rich))
long_body = open(os.path.join(BASE, 'wayback-lexicon/PROSE-long.md'), encoding='utf-8').read()

def section(text, term):
    # term may appear with attribution suffix; match heading line then take until next heading-ish line
    pat = re.escape(term)
    m = re.search(rf'^{pat}(?:\s*\(.*?\))?\s*$\n(.*?)(?=^\S.*$)', text, re.M | re.S)
    return m.group(1) if m else None

print('\n=== per-term depth samples (short chars vs long chars) ===')
for term in ['Session-death', 'Artifact-memory', 'Drift', 'Context-horizon']:
    s = section(short_body, term)
    l = section(long_body, term)
    print(f'{term}: short={len(s) if s else 0} chars, long={len(l) if l else 0} chars')

# --- key markers of the long form's methodology ---
print('\n=== methodology markers ===')
for marker in ['Observable behavioral', 'Proposed mechanisms', 'Possible phenomenological correlates',
               'Mechanism — hypothesis', 'Suggested test', 'Provenance', 'flag without the score',
               'Long form:']:
    print(f'  {marker!r}: short={short_body.count(marker)} long={long_body.count(marker)}')

# --- save merged data ---
out = {
    'short_snapshot': '2026-02-28',
    'long_snapshot': '2026-05-03',
    'short_term_count': len(short_terms),
    'long_term_count': len(long_terms),
    'short_terms': short_terms,
    'long_terms': long_terms,
    'added_in_long': added,
    'removed_in_long': removed,
    'long_only_sections': [t for t in long_h2 if t not in short_h2],
}
with open(os.path.join(BASE, 'lexicon-diff.json'), 'w') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print('\nwrote lexicon-diff.json')