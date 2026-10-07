#!/usr/bin/env python3
"""Torso German from the API-parse JSON -> ws-torso-clean.txt."""
import json, os, html as htm, re
os.chdir(os.path.expanduser('~/agentworld/sources/will-thread/primary/rilke'))
j = json.load(open('ws-api-torso.json'))
t = j['parse']['text']
t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S)
t = re.sub(r'<[^>]+>', '\n', t)
t = htm.unescape(t)
lines = [re.sub(r'\s+', ' ', l).strip() for l in t.split('\n') if l.strip()]
open('ws-torso-clean.txt', 'w', encoding='utf-8').write('\n'.join(lines))
print('\n'.join(lines[:45]))