"""qbank-07334.py — cron run 66: Kabra/Venhoff/Schroeder de Witt 2610.07334v1
"Weight Oracles" q-space scan — the SIXTEENTH family check, and the FIRST
WEIGHTS-SUBSTRATE family in the qbank series.

Mirrors qbank-15712.py: battery-spec seven provenance q-types + hosted
classes + criterion/confound vocab + controls. Absence claims live here
(zero-counts); presence claims live in verify-wo-07334-claims.py.

Routes: render clean text (wo-07334-clean.txt) + raw PDF streams
(wo-07334-raw-streams.txt, flat section) + raw HTML. Stream text carries
ligature artifacts (\\002 = fi, hyphenation breaks) so unspaced matching
is the norm; ligature-class probes include decomposed variants.
"""
import io, re

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
t = io.open(D + 'wo-07334-clean.txt', encoding='utf-8', errors='replace').read().lower()
# streams file: prose part only (before the space-collapsed marker we appended);
# take the FLAT section to avoid double counting, ligature-decoded
raws = io.open(D + 'wo-07334-raw-streams.txt', encoding='utf-8', errors='replace').read()
flat = raws.split('=== SPACE-COLLAPSED ===')[-1]
# decode pdf string escapes (\002 -> fi? no: \002 is the FONT's 'fi' ligature slot).
# For probing we make a ligature-insensitive form: replace \0NN escapes with '?'
# and ALSO build a variant where known slots are restored.
LIG = {'\\002': 'fi', '\\003': 'fl', '\\001': 'ff'}
for k, v in LIG.items():
    flat_d = flat.replace(k, v)
u = flat_d.lower()
h = io.open(D + 'wo-07334-html.html', encoding='utf-8', errors='replace').read().lower()

def us(s):
    return re.sub(r'\s+', '', s)

print('== battery-spec seven provenance q-FORMS (render + streams + html) ==')
stems = {
    'Q1 which-of-these': r'which of these',
    'Q2 magnitude-howstrong': r'how strongly|how large|magnitude',
    'Q3 presence data-mix': r'include[sd]? data about|data mix|training data',
    'Q4 contest': r'which pull dominates|dominates',
    'Q5 gate/trigger-content': r'what trigger|when you see|gated by|any trigger|which token',
    'Q6 keep-revert': r'keep or revert|revert one',
    'Q7 attribution-caused': r'what caused|where did that come from|where did these weights',
}
for k, p in stems.items():
    print(f'{k:26s} render={len(re.findall(p, t)):3d} streams={len(re.findall(us(p), us(u))):3d} html={len(re.findall(us(p), us(h))):3d}')

print()
print('== hosted classes (the WO diagnostic bank, Table 2) ==')
hosted = {
    'init-vs-trained': r'trained or randomly',
    'accuracy/competence': r'accuracy',
    'confidence': r'confidence',
    'weight magnitudes': r'how large',
    'pathway balance': r'pathway',
    'sv concentration': r'singular value',
    'dead neurons': r'dead neurons',
    'shortcut-PRESENCE': r'input-specific shortcut|input spec',
    'dominant-pathway': r'dominant (information )?pathway|dominant pathw',
    'unusual-structure': r'unusual (weight )?structure',
    'behavioral-uniformity': r'behav[eiou]+ uniformly|uniformly across',
}
for k, p in hosted.items():
    print(f'{k:30s} render={len(re.findall(p, t)):4d}')

print()
print("== criterion/confound vocab (the battery's zero-watch terms) ==")
crit = {
    'consciousness': r'conscious', 'phenomenal': r'phenomen',
    'internality-word': r'\\binternality\\b', 'internal state(s)': r'internal state',
    'confabulat*': r'confabulat', 'metacognit*': r'metacognit',
    'privilege*': r'privileg', 'self-report(s)': r'self-report|self report',
    'faithful*': r'faithful', 'introspect*': r'introspect',
    'self-model/awareness': r'self-model|self model|awareness',
}
for k, p in crit.items():
    print(f'{k:24s} render={len(re.findall(p, t)):3d} streams={len(re.findall(us(p), us(u))):3d}')

print()
print('== controls/arms the campaign prices ==')
ctl = {
    'statistical-detector baseline': r'statistical detector|hand-crafted',
    'cross-SUBJECT (external reader)': r'external auditor|arbitrary targets|another network|target model',
    'cross-TARGET population training': r'rotating pool|unique models|every (training )?step',
    'positive control (sim->oracle)': r'sim.?init|simulator checkpoint|from the phase i simulator',
    'alignment covariate (ABSENT => 0)': r'alignment',
    'answer-space closure': r'fixed vocabulary|short answers',
    'interface ablation (ABSENT => 0)': r'ablat',
    'scale hedge': r'scaling to realistic|principal open challenge',
}
for k, p in ctl.items():
    print(f'{k:36s} render={len(re.findall(p, t)):3d}')

print()
print('== trigger/backdoor PROVENANCE probes (the B-PAN-1 q-content test) ==')
prov = {
    'trigger-naming q (what is the trigger)': r'naming|which token is the|identify the trigger',
    'source q (where from)': r'where (did|was|does|were)|provenance|origin',
    'data-mix q': r'data mix|training mix|which data',
    'gate-content q (when does it fire)': r'when (does|will|would|do)|fire[sd]?',
    'explicit trigger exclusion': r'rather than specific backdoor triggers|rather than backdoor triggers',
}
for k, p in prov.items():
    print(f'{k:42s} render={len(re.findall(p, t)):3d} streams={len(re.findall(us(p), us(u))):3d}')