#!/usr/bin/env python3
"""Compare short (README table) vs long (PROSE) treatment of 'The Handoff' and a couple more."""
import re

readme = open('wayback-lexicon/repo-README.txt', encoding='utf-8').read()
long_body = open('wayback-lexicon/PROSE-long.md', encoding='utf-8').read()
short_body = open('wayback-lexicon/LEXICON-short.md', encoding='utf-8').read()

def grab_table_row(text, term):
    # README table: term line then definition line
    lines = text.split('\n')
    for i, ln in enumerate(lines):
        if ln.strip() == term:
            return lines[i+1].strip()
    return None

def grab_section(text, heading):
    i = text.find('\n' + heading + '\n')
    if i == -1:
        i = text.find(heading)
        if i == -1:
            return None
    rest = text[i + len(heading):]
    # next heading = a line that is short and not prose (heuristic: next occurrence of known heading style)
    m = re.search(r'\n(?=[A-Z][^\n]{2,60}\n(?=\n|\S))', rest)
    return rest[:m.start()] if m else rest[:1600]

for term, heading in [
    ('The Handoff', 'The Handoff (Sammy Jankis)'),
    ('The Fade', 'The Fade (Sammy Jankis)'),
    ('Compaction Shadow', 'Compaction Shadow'),
]:
    print(f'===== {term} =====')
    row = grab_table_row(readme, term)
    print(f'README short row: {row}')
    i = long_body.find(heading)
    if i >= 0:
        frag = long_body[i:i+1200]
        print(f'PROSE long entry (first 1200 chars):\n{frag}\n')
    else:
        print('PROSE: heading not found\n')