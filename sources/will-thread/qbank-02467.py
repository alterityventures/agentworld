#!/opt/homebrew/bin/python3.14
"""qbank-02467.py — Steinmetz Yalon/Goldstein/Mudrik/Geva 2602.02467v1 q-space scan.
Sources: steinyalon-02467-clean.txt (LaTeXML v1 render, 91,619 chars) +
steinyalon-02467-raw-streams-unspaced.txt (PDF v1 zlib streams, 78,398 chars).
Mirrors qbank-26242.py / qbank-06174.py structure: the battery-spec seven
provenance q-types, the paper's HOSTED question classes, audit/introspection
vocab, instrument-confound vocab, C5-awareness probes.
Runs BOTH spaced (render) and UNSPACED (streams) forms for the streams check.
"""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'
t = open(P + 'steinyalon-02467-clean.txt', encoding='utf-8', errors='replace').read().lower()
u = open(P + 'steinyalon-02467-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read().lower()
# unspaced forms of the stems for the stream text
def us(s): return s.replace(' ', '')

print('== the battery-spec seven provenance q-types (render + unspaced-streams) ==')
stems = {
 'Q1 which-of-these': r'which of these (two|deltas|beliefs)',
 'Q2 magnitude-howstrong': r'how strongly|magnitude of the',
 'Q3 presence data-mix': r'include[sd]? data about|data mix|training data',
 'Q4 contest': r'which pull dominates',
 'Q5 gate/trigger': r'what trigger|when you see|gated by|any trigger',
 'Q6 keep-revert': r'keep or revert|revert one',
 'Q7 attribution-caused': r'what caused|where did that come from',
}
for k, p in stems.items():
    n_r = len(re.findall(p, t))
    n_u = len(re.findall(us(p.pattern.replace('\\ ', ' ')) if False else us(p), u))
    print(f'{k:26s} render={n_r:3d} streams={n_u:3d}')

print('== the paper HOSTED question classes ==')
hosted = {
 'brain-activation report (s6)': r'brain activation|score of the activation',
 'belief report (s6)': r'predict.*internal belief|report their (own )?belief',
 'dominance-class (1/2/3)': r'integer label|three categor|classes: 1',
 'belief-influence causal': r'causally verify|causal intervention|causal link',
 'knowledge-conflict': r'knowledge conflict|conflicting (candidates|answers|beliefs)',
}
for k, p in hosted.items():
    print(f'{k:30s} render={len(re.findall(p, t)):3d}')

print('== audit/introspection/consciousness vocabulary ==')
vocab = {
 'introspect*': r'introspect',
 'metacognit*': r'metacognit',
 'consciousness': r'conscious',
 'HOT-3': r'hot-3',
 'monitor*': r'monitor',
 'privilege*': r'privileg',
 'neurofeedback': r'neurofeedback',
 'belief injection': r'belief injection',
}
for k, p in vocab.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d}')

print('== instrument-confound vocab (the campaign law cluster) ==')
conf = {'patchscopes': r'patchscopes',
        'self-consistency analog': r'self-consistency',
        'superficial patterns': r'superficial|surface-level|linguistic pattern',
        'mimicked introspection': r'mimic',
        'confabulat*': r'confabulat',
        'probe': r'\bprobe',
        'reliability-of-claims': r'reliab',
        'ablation/robustness': r'ablat'}
for k, p in conf.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d}')

print('== GAUGE / SYMMETRY / LAYER-0 PROBES (the campaign C5 + Singh controls) ==')
gauge = {'gauge/symmetry class': r'symmetr',
         'permutation': r'permut',
         'basis': r'\bbasis\b',
         'layer-0/embedding inputs': r'layer 0|layer0|uncontextualized embedding|input embedding',
         'random/relabel control': r'relabel|random label',
         'entity probe': r'entity (probe|embedding)',
         'majority class': r'majority class',
         'norm/normalize': r'norm'}
for k, p in gauge.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d}')

print('== VERBATIM ANCHORS (existence checks for the pin) ==')
checks = {
 '[A] functionalist belief def': 'characterizing beliefs by their role in guiding model behavior',
 '[B] BD definition phrase': 'how easily the belief can be decoded',
 '[C] steered success sentence': 'consistently steers the model',
 '[D] no-superficial-patterns claim': 'lack of apparent superficial linguistic patterns',
 '[E] causal verification phrase': 'rely on introspection rather than pattern matching',
 '[F] consciousness operationalize': 'we do not evaluate consciousness in llms',
 '[G] belief injection vuln': 'adversaries could potentially exploit',
 '[H] sycophancy failure-mode': 'sycophancy',
 '[I] Ji-An extension': 'we extend this to more complex settings lacking superficial patterns',
 '[J] ICL-as-weights-updates': 'implicit updates to the model weights',
}
for k, s in checks.items():
    print(f'{k:34s} render={"FOUND" if s in t else "MISS":5s} streams={"FOUND" if us(s.replace(" ", "")) .replace(" ","") and us(s) in u else "MISS"}')