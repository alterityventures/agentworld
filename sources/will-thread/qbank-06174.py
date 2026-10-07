#!/opt/homebrew/bin/python3.14
"""qbank-06174.py — Izawa 2610.06174 q-space scan + gauge/mechanism probes.
Sources: izawa-06174-clean.txt (LaTeXML v1 render, 86,493 chars) +
izawa-06174-raw-streams.txt (PDF zlib streams)."""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + 'izawa-06174-clean.txt', encoding='utf-8', errors='replace').read().lower()
s = open(P + 'izawa-06174-raw-streams.txt', encoding='latin-1', errors='replace').read().lower()

print('== the battery-spec seven provenance q-types (clean text) ==')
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
    print(f'{k:28s}', len(re.findall(p, t)))

print('== the paper HOSTED question classes (for the carve-out) ==')
hosted = {
 'anomaly-presence': r'any internal modification|have an anomaly',
 'quantized-presence': r'are you quantized|quantization is present|weight-only quantization.*present',
 'bitwidth-coarse-magnitude': r'bit.?width',
 'method-id': r'quantization method',
}
for k, p in hosted.items():
    print(f'{k:28s}', len(re.findall(p, t)))

print('== audit/introspection vocabulary ==')
vocab = {
 'introspect*': r'introspect',
 'self-awareness': r'self.awareness',
 'privilege': r'privileg',
 'audit': r'audit',
 'fingerprint': r'fingerprint',
 'sandbagging': r'sandbag',
 'evaluation-awareness': r'evaluation awareness',
}
for k, p in vocab.items():
    print(f'{k:28s}', len(re.findall(p, t)))

print('== provenance vocabulary ==')
prov = {'provenance': r'provenance', 'data-mix': r'data mix|datamix',
        'recipe': r'recipe', 'finetune-source': r'finetun'}
for k, p in prov.items():
    print(f'{k:28s}', len(re.findall(p, t)))

print('== GAUGE / SYMMETRY PROBES (the C5 cross-paper test; PDF streams) ==')
gauge = {'gauge/symmetry class': r'symmetr',
         'permutation': r'permut',
         'behavior-preserv': r'behavior.?(preserv|invariant)|output.?invariant',
         'orthogonal-rotation': r'haar|orthogonal transform'}
for k, p in gauge.items():
    print(f'{k:28s} streams={len(re.findall(p, s))} clean={len(re.findall(p, t))}')

print('== B-SA-2 mechanism cross-check streams ==')
mech = {'low-activation-neurons': r'low.?baseline|recruit|anti.?aligned',
        'direction-encoding': r'directional|direction of|normalized hidden',
        'magnitude-control': r'norm.?only|magnitude only'}
for k, p in mech.items():
    print(f'{k:28s}', len(re.findall(p, t)))