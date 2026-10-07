#!/usr/bin/env python3
"""Locate the Mitchell Torso text inside poets.org HTML (class-name agnostic)."""
import os, re, html as htm
os.chdir(os.path.expanduser('~/agentworld/sources/will-thread/primary/rilke'))
raw = open('poetsorg-torso.html', encoding='utf-8', errors='replace').read()
idx = raw.find('legendary head')
if idx == -1:
    print('legendary not found; trying "ripens"'); idx = raw.find('ripens')
start = max(0, idx - 400)
end = min(len(raw), idx + 3000)
seg = raw[start:end]
seg = re.sub(r'<br\s*/?>', '\n', seg, flags=re.I)
seg = re.sub(r'</p>', '\n', seg, flags=re.I)
seg = re.sub(r'<[^>]+>', ' ', seg)
seg = htm.unescape(seg)
lines = [re.sub(r'\s+', ' ', l).strip() for l in seg.split('\n')]
lines = [l for l in lines if l]
open('poetsorg-torso-clean.txt', 'w', encoding='utf-8').write('\n'.join(lines))
print('\n'.join(lines))