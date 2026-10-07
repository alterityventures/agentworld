#!/usr/bin/env python3
"""Collate textgrid (Marie manuscript text) E1 opening vs wikisource print text."""
import os, re, html as htm
os.chdir(os.path.expanduser('~/agentworld/sources/will-thread/primary/rilke'))
raw = open('textgrid-tc6v.html', encoding='utf-8', errors='replace').read()
t = re.sub(r'<[^>]+>', ' ', raw)
t = htm.unescape(t)
t = re.sub(r'\s+', ' ', t)
# first 1200 chars after 'Die erste Elegie'
i = t.find('Die erste Elegie')
ms_e1 = t[i:i+800]
print('MS/TG:', ms_e1[:600])
print()
ws = open('ws-e1-clean.txt', encoding='utf-8').read()
ws_e1 = re.sub(r'\s+', ' ', ws)[:600]
print('WS/PRINT:', ws_e1[:600])