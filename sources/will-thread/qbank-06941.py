#!/opt/homebrew/bin/python3.14
"""qbank-06941.py — Run 59: McKenzie et al. 2602.06941v3 (AE Studio) ESR q-space scan (the FOURTEENTH family check: spontaneous-resistance class)."""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + '2602.06941-clean.txt', encoding='utf-8', errors='replace').read().lower()
u = open(P + '2602.06941-raw-streams.txt', encoding='latin-1', errors='replace').read().lower()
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
hosted = {'explicit ESR (verbal restart)': r'esr|multi-attempt|restart',
          'detection event': r'detect',
          'sustained resistance': r'resist',
          'introspect-vocab': r'introspect|self-monitor|self-correct'}
for k, p in hosted.items():
    print(f'{k:28s} render={len(re.findall(p, t)):4d}')

print('== criterion/confound vocab ==')
crit = {'grounding': r'grounding|causally depend', 'internality': r'\binternality\b',
        'internal state(s)/monitor': r'internal.state|internal monitor',
        'confabulat*': r'confabulat', 'metacognit*': r'metacognit', 'consciousness': r'conscious',
        'privilege*': r'privileg', 'attention schema': r'attention schema'}
for k, p in crit.items():
    print(f'{k:24s} render={len(re.findall(p, t)):3d}')

print('== controls the campaign prices ==')
ctl = {'text-conditioned (prefill)': r'text-condition|prefill',
       'random-latent control': r'random-latent|random latent',
       'held-out prompts': r'held-out prompt',
       'matched-prefix': r'matched-prefix',
       'no-steering baseline': r'no-steering|without steering',
       'gauge/symmetry': r'symmetr', 'relabel': r'relabel', 'layer-0': r'layer 0|layer0',
       'steering-strength window': r'non-monotonic|intermediate boost'}
for k, p in ctl.items():
    print(f'{k:26s} render={len(re.findall(p, t)):4d}')

print('== VERBATIM ANCHORS ==')
checks = {
 '[a] ESR defined': 'endogenous steering resistance (esr)',
 '[b] two-component decomp': 'detection (text-conditioned',
 '[c] sustained-resistance': 'sustained resistance, rather than the moment of correction',
 '[d] latents-causal': 'plays a causal role in producing explicit self-correction',
 '[e] cautious-circuit': 'stop short of claiming a cleanly characterized monitoring circuit',
 '[f] finetune-dissociation': 'does not increase success rate',
 '[g] no-way-distinguish': 'no way to distinguish the two',
}
for k, s in checks.items():
    print(f'{k:30s} render={"FOUND" if s in t else "MISS":5s} streams={"FOUND" if us(s) in u else "MISS"}')