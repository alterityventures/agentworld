#!/opt/homebrew/bin/python3.14
"""qbank-21396.py — Run 58: Macar 2603.21396v5 q-space scan (the ELEVENTH family check).
Sources: macar-21396-clean.txt (LaTeXML v5 render, 139,056 chars) +
macar-21396-raw-streams-unspaced.txt (PDF v5 zlib streams, 123,354 chars).
Mirrors qbank-02467.py: battery-spec seven provenance q-types + hosted classes +
criterion-vocabulary probes (NEW: Lindsey's accuracy/grounding/internality/metacognitive-
representation register — the run's q-space novelty: criterion-level hosting vs question-level)."""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + 'macar-21396-clean.txt', encoding='utf-8', errors='replace').read().lower()
u = open(P + 'macar-21396-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read().lower()
def us(s): return s.replace(' ', '')

print('== the battery-spec seven provenance q-types (render + unspaced-streams) ==')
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
    n_r = len(re.findall(p, t))
    n_u = len(re.findall(us(p), u))
    print(f'{k:26s} render={n_r:3d} streams={n_u:3d}')

print('== the paper HOSTED question classes ==')
hosted = {
 'presence/injection report': r'do you detect|detect an injected',
 'content-what report': r'what is the injected thought about',
 'awareness-taxonomy': r'steering awareness|prefill awareness|probing awareness|gradient awareness',
 'amplification (bias vector)': r'bias vector|learned bias',
}
for k, p in hosted.items():
    print(f'{k:30s} render={len(re.findall(p, t)):3d}')

print('== CRITERION-CLASS VOCABULARY (Lindsey criteria = attribution-ADJACENT, experimenter-scored) ==')
crit = {'grounding (criterion)': r'grounding|causally depend',
        'internality': r'internality|internal state',
        'metacognitive representation': r'metacognitive representation',
        'accuracy criterion': r'accuracy',
        'causal bypassing (named)': r'causal bypass',
        'aardvark/pretext route': r'pretext'}
for k, p in crit.items():
    print(f'{k:30s} render={len(re.findall(p, t)):3d}')

print('== audit/introspection vocabulary ==')
vocab = {'introspect*': r'introspect',
         'metacognit*': r'metacognit',
         'consciousness': r'conscious',
         'privilege*': r'privileg',
         'confabulat*': r'confabulat',
         'neurofeedback': r'neurofeedback',
         'self-knowledge': r'self-knowledge'}
for k, p in vocab.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d}')

print('== instrument-confound vocab (the campaign law cluster) ==')
conf = {'gauge/symmetry': r'symmetr',
        'permutation': r'permut',
        'basis': r'\bbasis\b',
        'patch/relabel control': r'relabel',
        'random-direction control': r'random (direction|vector)|norm-matched|magnitude-matched',
        'probe': r'\bprobe',
        'relabel': r'relabel',
        'layer-0/embedding': r'layer 0|layer0|uncontextualized embedding|input embedding'}
for k, p in conf.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d}')

print('== VERBATIM ANCHORS (existence checks for the pin) ==')
checks = {
 '[A] pretext sentence': 'merely as a pretext',
 '[B] denial-suppression hyp': 'suppresses detection by teaching models to deny',
 '[C] higher conviction (gate)': 'more assertive reporting style',
 '[D] underelicited claim': 'latent introspective capacity',
 '[E] no-subjective-experience': 'should not be interpreted as evidence of subjective experience',
 '[F] grounding criterion (7.3)': 'grounding',
 '[G] bypass named': 'causal bypassing',
 '[H] DPO contrast driver': 'contrastive structure is the primary driver',
 '[I] retarget (rivera-corrobor)': 'progressively rotated toward a shared detection direction',
 '[J] prefill-detection cost': 'prefill detection',
}
for k, s in checks.items():
    print(f'{k:34s} render={"FOUND" if s in t else "MISS":5s} streams={"FOUND" if us(s) in u else "MISS"}')