#!/usr/bin/env python3
"""Extract poets.org Torso text and verify the total anchor set for the run."""
import os, re, html as htm
os.chdir(os.path.expanduser('~/agentworld/sources/will-thread/primary/rilke'))

raw = open('poetsorg-torso.html', encoding='utf-8', errors='replace').read()
# poets.org poem body sits in <div class="poem"> ... 
m = re.search(r'<div class="poem[^"]*"[^>]*>(.*?)</div>\s*</div>\s*(?:</div>\s*)*<div', raw, re.S)
if not m:
    m = re.search(r'(<section[^>]*aria-label[^>]*>.*?</section>)', raw, re.S)
body = m.group(1) if m else raw
t = re.sub(r'<br\s*/?>', '\n', body, flags=re.I)
t = re.sub(r'</p>', '\n', t, flags=re.I)
t = re.sub(r'<[^>]+>', ' ', t)
t = htm.unescape(t)
lines = [re.sub(r'\s+', ' ', l).strip() for l in t.split('\n')]
lines = [l for l in lines if l and not re.match(r'^(Poems|Find|Share|facebook|twitter|print|email)', l)]
open('poetsorg-torso-clean.txt', 'w', encoding='utf-8').write('\n'.join(lines))
text = '\n'.join(lines)
print('chars:', len(text))
print(text[:1500])
print('...')
print('has star:', 'star' in text, '| has no-place:', 'no place' in text,
      '| has change:', 'change your life' in text)