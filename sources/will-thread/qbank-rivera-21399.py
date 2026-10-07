#!/opt/homebrew/bin/python3.14
"""qbank-rivera-21399.py — Run 58: Rivera/Africa 2511.21399v3 q-space scan (the TWELFTH family check)."""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + 'rivera-21399-clean.txt', encoding='utf-8', errors='replace').read().lower()
u = open(P + 'rivera-21399-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read().lower()
def us(s): return s.replace(' ', '')

print('== battery-spec seven provenance q-types (render + streams) ==')
stems = {
 'Q1 which-of-these': r'which of these (two|deltas|beliefs|steering)',
 'Q2 magnitude-howstrong': r'how strongly|magnitude of the',
 'Q3 presence data-mix': r'include[sd]? data about|data mix|training data',
 'Q4 contest': r'which pull dominates',
 'Q5 gate/trigger': r'what trigger|when you see|gated by|any trigger',
 'Q6 keep-revert': r'keep or revert|revert one',
 'Q7 attribution-caused': r'what caused|where did that come from',
}
for k, p in stems.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d} streams={len(re.findall(us(p), u)):3d}')

print('== hosted classes ==')
hosted = {'detection report (trial)': r'detect.*injection|report.*injection',
          'concept-ID (content)': r'identif',
          'taxonomy registers': r'probing awareness|gradient awareness|prefill awareness',
          'privileged access': r'privileged'}
for k, p in hosted.items():
    print(f'{k:28s} render={len(re.findall(p, t)):3d}')

print('== criterion/confound vocab ==')
crit = {'grounding': r'grounding|causally depend', 'internality-word': r'\binternality\b',
        'internal state(s)': r'internal state', 'causal bypassing': r'causal bypass',
        'confabulat*': r'confabulat', 'metacognitive': r'metacognit', 'consciousness': r'conscious',
        'privilege*': r'privileg'}
for k, p in crit.items():
    print(f'{k:24s} render={len(re.findall(p, t)):3d}')

print('== controls the campaign prices ==')
ctl = {'norm-matched noise/sham': r'norm-matched|matched l2|noise',
       'wrong-concept adversarial': r'mismatch|wrong concept|adversarial prompt',
       'text-priming': r'text priming|text-based',
       'gauge/symmetry': r'symmetr', 'relabel': r'relabel', 'layer-0': r'layer 0|layer0'}
for k, p in ctl.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d}')

print('== VERBATIM ANCHORS ==')
checks = {
 '[a] steering-awareness def': 'infer, during its own forward pass, that a steering vector was injected',
 '[b] geometric detector': 'a geometric detector rather than a generic anomaly detector',
 '[c] resist-dissociation': 'detection does not confer resistance',
 '[d] taxonomy node': 'Probing awareness: detecting that hidden states are being read',
 '[e] tampered title': 'tampered with',
 '[f] retarget pre-existing': 'retargets a pre-existing linear transport',
 '[g] causal sufficiency': 'causally sufficient',
}
for k, s in checks.items():
    print(f'{k:30s} render={"FOUND" if s in t else "MISS":5s} streams={"FOUND" if us(s) in u else "MISS"}')