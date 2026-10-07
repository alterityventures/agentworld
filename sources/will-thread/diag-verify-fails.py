#!/opt/homebrew/bin/python3.14
"""Diagnose the 3 verifier FAILs before amending (zero-false-GREEN rule)."""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
rend = open(P + 'steinyalon-02467-clean.txt', encoding='utf-8', errors='replace').read()

print('=== 15/16: what characters surround Δ= in the render? ===')
for m in re.finditer(r'Δ\s*=\s*\S{0,8}', rend):
    seg = rend[m.start():m.start()+14]
    print(repr(seg))

print('=== 57: Slocum citation forms present? ===')
idx = rend.find('Slocum')
print('first Slocum idx:', idx)
print(repr(rend[idx-40:idx+240]) if idx != -1 else 'ABSENT')
print('inline form count (Slocum et al. (2025)):', rend.count('Slocum et al. (2025)'))
print('ref-list form (Slocum, S.,):', rend.count('Slocum, S.,'))