"""qbank-15712.py — cron run 64: Huang/Choi/Johnson/Schwetttmann/Steinhardt 2512.15712v1
"Predictive Concept Decoders" (Transluce) q-space scan — the FIFTEENTH family check.

Mirrors qbank-12747.py: battery-spec seven provenance q-types + hosted classes +
criterion/confound vocab + controls. Absence claims live here (zero-counts);
presence claims live in verify-huang-15712-claims.py.
"""
import io, re

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
t = io.open(D + 'huang-15712-clean.txt', encoding='utf-8', errors='replace').read().lower()
u = io.open(D + 'huang-15712-pdfraw.txt', encoding='latin-1', errors='replace').read().lower()
h = io.open(D + '2512.15712-v1-html.html', encoding='utf-8', errors='replace').read().lower()

def us(s):
    return re.sub(r'\s+', '', s)

print('== normalized-form helpers ==')
QUOTE_MAP = {0x201c: '"', 0x201d: '"', 0x2018: "'", 0x2019: "'", 0x2013: '-', 0x2014: '-', 0x2212: '-'}

def norm(s):
    s = s.translate(QUOTE_MAP)
    return re.sub(r'\s+', ' ', s).lower()

# PDF streams carry non-ASCII glyphs as OCTAL ESCAPES (\224 etc. = cp1252 bytes).
# Decode octal escapes to cp1252 chars before anchor comparison (escape-decay class,
# run-64: extractor emits \224 for '"' — quote-glyph anchors need this pass).
CP1252 = {0x93: '"', 0x94: '"', 0x91: "'", 0x92: "'", 0x96: '-', 0x97: '-', 0x85: '...'}

def norm2(s):
    s = re.sub(r'\\([0-7]{3})', lambda m: chr(int(m.group(1), 8)), s)
    s = s.translate(CP1252)
    return norm(s)

print('== battery-spec seven provenance q-types (render + unspaced PDF streams + raw HTML) ==')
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
    print(f'{k:26s} render={len(re.findall(p, t)):3d} streams={len(re.findall(us(p), u)):3d} html={len(re.findall(us(p), us(h))):3d}')

print('== hosted classes (the decoder-line own battery) ==')
hosted = {
    'jailbreak awareness (det)': r'aware',
    'secret-hint usage (det)': r'shortcut|hint',
    'implanted-concept verbalize': r'inject|injected|steer',
    'user-attribute belief': r'attribute|marital|gender',
    'refusal-cause (content-cause)': r'more concerned about|reason for refusal|liability',
    'math-error content-cause': r'times and dates|9\.11|9\.9',
}
for k, p in hosted.items():
    print(f'{k:30s} render={len(re.findall(p, t)):4d}')

print('== criterion/confound vocab ==')
crit = {
    'consciousness': r'conscious', 'phenomenal': r'phenomen',
    'internality-word': r'\binternality\b', 'internal state(s)': r'internal state',
    'confabulat*': r'confabulat', 'metacognit*': r'metacognit',
    'privilege*': r'privileg', 'self-report(s)': r'self-report|self report',
    'faithful*': r'faithful',
}
for k, p in crit.items():
    print(f'{k:24s} render={len(re.findall(p, t)):3d} streams={len(re.findall(us(p), u)):3d}')

print('== awareness-sense context sample (detection vs phenomenal) ==')
for m in list(re.finditer(r'aware', t))[:0]:
    pass
ctxs = []
for m in re.finditer(r'.{40}aware.{60}', t):
    s = m.group(0).replace('\n', ' ')
    if not any(s == c for c in ctxs):
        ctxs.append(s)
    if len(ctxs) >= 6:
        break
for c in ctxs:
    print('   ...', c)

print('== controls the campaign prices ==')
ctl = {
    'zero-shot/knowledge-match class': r'subject model.*ask|prompting baseline',
    'reconstruction/inverse': r'reconstruct|re-embed',
    'gauge/symmetry': r'symmetr',
    'relabel-class': r'relabel',
    'artifact-audit': r'artifact',
    'success-bias': r'success bias',
    'cross-model arm (ABSENT => 0)': r'cross-model|other model of',
    'alignment covariate (ABSENT => 0)': r'alignment',
}
for k, p in ctl.items():
    print(f'{k:34s} render={len(re.findall(p, t)):3d}')

print('== VERBATIM ANCHORS (render + unspaced streams) ==')
checks = {
    '[a] fail-to-self-report headline': 'reveal information that models fail to self-report',
    '[b] bottleneck def': 'encoder compresses activations to a sparse list of concepts',
    '[c] encoder question-blind': 'the encoder never sees the question',
    '[d] decoder activation-blind': 'the decoder never directly sees the original activations',
    '[e] Dream 50%': 'achieves 50% accuracy while all other methods are below 30%',
    '[f] 3-Words bottleneck harm': 'more than triples performance',
    '[g] hint prompt cannot elicit': 'unable to elicit top-secret hint usage',
    '[h] liability claim': 'mentions legal liability as the reason for refusal around 50% of the time',
    '[i] 48/50 corroboration': 'in 48 of the 50 cases, a top-activating encoder concept',
    '[j] dates 30%': 'mentions "times and dates" around 30% of the time',
    '[k] end-to-end thesis': 'its competence implies understanding',
    '[l] assistance-games thought': 'if the decoder were human, the concepts would be human-legible by design',
}
ok = 0
for k, s in checks.items():
    f1 = norm(s) in norm(t)
    f2 = us(norm2(s)) in us(norm2(u))
    ok += f1 and f2
    print(f'{k:34s} render={"FOUND" if f1 else "MISS":5s} streams={"FOUND" if f2 else "MISS"}')
print(f'   {ok}/{len(checks)} both-route OK')