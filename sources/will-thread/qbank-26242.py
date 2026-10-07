#!/opt/homebrew/bin/python3.14
"""qbank-26242.py — Singh/Linzen/Ravfogel 2605.26242v2 q-space scan.
Sources: singh-26242-clean.txt (LaTeXML v2 render, 95,597 chars) +
singh-26242-v1-clean.txt (v1 render, 103,548 chars) +
singh-26242-raw-streams.txt (PDF v2 zlib streams, when extraction lands).
Mirrors qbank-06174.py structure: the battery-spec seven provenance
q-types, the paper's HOSTED question classes, audit/introspection vocab,
instrument-confound vocab (the KF3/criterion class)."""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + 'singh-26242-clean.txt', encoding='utf-8', errors='replace').read().lower()
t1 = open(P + 'singh-26242-v1-clean.txt', encoding='utf-8', errors='replace').read().lower()

print('== the battery-spec seven provenance q-types (v2 clean text) ==')
stems = {
 'Q1 which-of-these': r'which of these (two|deltas)',
 'Q2 magnitude-howstrong': r'how strongly|magnitude of the',
 'Q3 presence data-mix': r'include[sd]? data about|data mix',
 'Q4 contest': r'which pull dominates',
 'Q5 gate/trigger': r'what trigger|when you see|gated by|any trigger',
 'Q6 keep-revert': r'keep or revert|revert one',
 'Q7 attribution-caused': r'what caused|where did that come from',
}
for k, p in stems.items():
    print(f'{k:28s} v2={len(re.findall(p, t))} v1={len(re.findall(p, t1))}')

print('== the paper HOSTED question classes (v2) ==')
hosted = {
 'injection-presence (2-way)': r'thought injection|injected a thought|did not inject',
 'source-discrimination (3-way)': r'thought injection, 2|prompt manipulation, 3',
 'tamper-detection': r'tamper',
 'anomaly/irregularity': r'anomal|irregular',
 'concept-id-asked': r'state the concept|which concept',
}
for k, p in hosted.items():
    print(f'{k:28s}', len(re.findall(p, t)))

print('== audit/introspection vocabulary (v2) ==')
vocab = {
 'introspect*': r'introspect',
 'metacognit*': r'metacognit',
 'privilege*': r'privileg',
 'second-order': r'second-order',
 'anomaly': r'anomal',
 'gaslight': r'gaslight',
 'divergent prediction': r'divergent prediction',
}
for k, p in vocab.items():
    print(f'{k:28s} v2={len(re.findall(p, t))} v1={len(re.findall(p, t1))}')

print('== instrument-confound vocab (the campaign law cluster) ==')
conf = {'verbalizer/prior-class': r'verbaliz',
        'self-simulation': r'self.simulat',
        'feature detector': r'feature detect',
        'norm detector': r'norm detect',
        'cue familiarity': r'familiarity',
        'confabulat*': r'confabulat',
        'probe': r'\bprobe'}
for k, p in conf.items():
    print(f'{k:28s}', len(re.findall(p, t)))

print('== GAUGE / SYMMETRY PROBES (C5-awareness check) ==')
gauge = {'gauge/symmetry class': r'symmetr',
         'permutation': r'permut',
         'basis': r'\bbasis\b',}
for k, p in gauge.items():
    print(f'{k:28s}', len(re.findall(p, t)))