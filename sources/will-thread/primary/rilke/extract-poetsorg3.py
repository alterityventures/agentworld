#!/usr/bin/env python3
"""Torso from poets.org schema.org JSON-LD description field."""
import os, re, json
os.chdir(os.path.expanduser('~/agentworld/sources/will-thread/primary/rilke'))
raw = open('poetsorg-torso.html', encoding='utf-8', errors='replace').read()
# the poem lives in a JSON-LD @graph entry's "description" (escaped \n)
idx = raw.find('"description"')
# grab several description-looking fields
descs = re.findall(r'"description"\s*:\s*"((?:[^"\\]|\\.)*)"', raw)
best = ''
for d in descs:
    if 'legendary head' in d:
        best = d
        break
if not best:
    for d in descs:
        if 'change your life' in d:
            best = d
            break
t = json.loads('"' + best + '"')  # unescape the JS string
t = t.replace('\n', '\n')
open('poetsorg-torso-clean.txt', 'w', encoding='utf-8').write(t)
print(t)