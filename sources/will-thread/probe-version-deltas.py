#!/opt/homebrew/bin/python3.14
"""Run 58: version-delta probes on Macar v5 + Rivera v3 PDF streams (unspaced).
Macar: the LaTeXML auto-stamp 'code is committed as arXiv:<ID>' string is v1-only;
       also probe the Godet-2025b citation (when did 'via localization' enter).
Rivera: the Macar-citation ID candidates 2601.03124 / 2601.01285 / other 2601 candidates."""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'

def us(s):
    return s.replace(' ', '')

mac = open(P + 'macar-21396-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read()
riv = open(P + 'rivera-21399-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read()

print('== MACAR v5 streams probes ==')
for probe, why in [
    ('2603.21396', 'ID occurrences',),
    ('codeiscommittedasarXiv:2603.21396', 'LaTeXML v1-only auto-stamp string',),
    ('iscommittedasarXiv', 'auto-stamp stem looser',),
    ('Introspectionvialocalization', 'Godet 2025b present in v5?',),
    ('Introspectionorconfusion', 'Godet 2025a present in v5?',),
    ('causalbypassing', 'Morris-Plunkett term',),
]:
    n = mac.count(us(probe))
    print(f'  {why:45s} "{probe[:40]}" count={n}')

print('== RIVERA v3 streams: Macar-ID candidates ==')
for cand in ['2601.03124', '2601.01285', '2601.11', '2601.02', '2601.03', '2603.21396', '2602.20031']:
    n = riv.count(cand)
    print(f'  {cand:12s} count={n}')
# context around any 2601 hit
for m in re.finditer(r'2601\.\d{4,5}', riv):
    print('  ctx:', riv[max(0, m.start()-80):m.end()+80].replace('\n', ' ')[:160])
    break

print('== RIVERA v3: Africa self-citation / prefill-awareness refs ==')
for probe, why in [
    ('Africaetal.', 'Africa et al. self-cite (Figure-6 node)',),
    ('PrefillAwareness', 'taxonomy node',),
    ('prefill', 'prefill presence',),
]:
    n = riv.count(us(probe))
    print(f'  {why:45s} "{probe[:30]}" count={n}')