"""stage-window2-r127.py — the windowed-needle successor (the r120
form's second ordinary exercise): parse the cs.LG submittedDate
[20261013..20261015] descending slice, emit the head ids/titles/datelines,
persist as the committed probe record. Byte-first: the raw XML is the
capture; this parse is derived from it."""
import re
import xml.etree.ElementTree as ET

RAW = '/Users/curtisfox/.hermes/cache/scratch/r127-window-raw.xml'
OUT = ('/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
       'arxiv-csLG-window2-2026-10-13_15-head.md')

ns = {'a': 'http://www.w3.org/2005/Atom'}
root = ET.parse(RAW).getroot()
entries = root.findall('a:entry', ns)
print('entries parsed:', len(entries))

rows = []
for e in entries:
    eid = e.find('a:id', ns).text.strip()
    title = re.sub(r'\s+', ' ', e.find('a:title', ns).text.strip())
    pub = e.find('a:published', ns).text.strip()
    authors = [a.find('a:name', ns).text.strip()
               for a in e.findall('a:author', ns)]
    rows.append({'id': eid, 'title': title, 'published': pub,
                 'n_authors': len(authors)})

head_ids = [r['id'] for r in rows]
print('distinct ids:', len(set(head_ids)))
for r in rows[:12]:
    print(f"  {r['id']}  {r['published']}  {r['title'][:80]}")

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# arXiv cs.LG window slice: submittedDate 2026-10-13..10-15 '
            'descending, head %d\n' % len(rows))
    f.write('# fetched %s (run 127\'s windowed needle; the r120 form\'s '
            'second ordinary exercise)\n' % '2026-10-15')
    f.write('# capture: scratch/r127-window-raw.xml (75,369 bytes, '
            'transient); this parse is the committed record\n\n')
    for r in rows:
        f.write(f"- {r['id']} | {r['published']} | "
                f"{r['n_authors']} auteurs | {r['title']}\n")
print('wrote', OUT)