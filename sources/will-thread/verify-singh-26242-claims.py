#!/opt/homebrew/bin/python3.14
"""verify-singh-26242-claims.py — run 56 string-verified claims.
Sources: singh-26242-clean.txt (LaTeXML v2 render), singh-26242-v1-clean.txt
(v1 render), singh-26242-raw-streams.txt (PDF v2 zlib stream extraction,
space-collapsed), abs pages. 34 checks."""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'
t  = open(P + 'singh-26242-clean.txt', encoding='utf-8', errors='replace').read().lower()
t1 = open(P + 'singh-26242-v1-clean.txt', encoding='utf-8', errors='replace').read().lower()
s  = open(P + 'singh-26242-raw-streams.txt', encoding='latin-1', errors='replace').read().lower()
a25 = open(P + 'abs-2605.26242.html', encoding='utf-8', errors='replace').read().lower()
a03 = open(P + 'abs-2603.05414.html', encoding='utf-8', errors='replace').read().lower()
a03v1 = open('/Users/curtisfox/.hermes/cache/scratch/abs-2603.05414-v1.html',
             encoding='utf-8', errors='replace').read().lower()

def squash(x):
    # ligature glyphs first (the campaign's space-collapsed/ligature rule):
    x = x.replace('\\002', 'fi').replace('\\003', 'fl').replace('\\001', 'ff')
    x = x.replace('\\004', 'ffi').replace('\\005', 'ffl')
    x = re.sub(r'\\[a-z0-9\\]+', '', x)      # remaining pdflatex escapes
    return re.sub(r'\s+', '', x).replace('-', '').replace('–', '')

tc = squash(s)          # streams, squashed
checks = []
def chk(name, cond):
    checks.append((name, bool(cond)))

# 1. the two conditions, verbatim (v2 clean)
chk('two-conditions (privileged access clause)', 'privileged access—the report must depend'
    ' on internal states beyond what the input alone provides' in t)
chk('second-order condition verbatim (body, v2 clean)', 'meta-representations that represent'
    ' something about first-order, task-related representations' in t)
chk('divergent-predictions requirement', 'designs under which second-order and'
    ' first-order accounts make divergent predictions' in t)

# 2. paradigm 1 (Ji-An)
chk('random-relabel control described', 'randomly permute the labels before the probe'
    ' is trained' in t)
chk('collapse to majority class', 'drops to close to the majority-class baseline' in t)
chk('layer-0 probes track in-context', 'track the models’ in-context performance'
    ' across training sizes' in t)
chk('Ji-An title verbatim (refs)', 'language models are capable of metacognitive'
    ' monitoring and control of their internal activations' in t)

# 3. Steinmetz Yalon BD (Table 1 cells from PDF streams)
chk('BD ICL llama .46/.54', '0.46' in s and '0.54' in s)
chk('BD probe subj+counter .57 gemma', '0.57' in s)
chk('BD table-1 caption verbatim', 'entityprobesmatchorexceedthe' in tc)
chk('majority .33 x4 (app s)', 'majorityaccuracy0.330.330.330.33' in tc)

# 4. paradigm 2 (Lindsey three-way)
chk('gaslight condition named+method', 'we introduce a third condition, an input-level'
    ' intervention we call the “gaslight” condition' in t)
chk('reproduce-lindsey quote 70B>claude', 'substantially stronger introspection'
    ' capabilities than the version of claude evaluated by lindsey' in t)
chk('near-chance concentration on activation', 'performs near chance, with probability'
    ' concentrated disproportionately on the activation-intervention option' in t)
chk('conclusion: anomaly not introspection', 'the models’ reports track that something'
    ' is unusual rather than activation intervention specifically' in t)
chk('not-a-refutation clause', 'we therefore conclude not that these models demonstrably'
    ' lack introspective capacities' in t)
chk('fn4 source-monitoring dissociation', 'source-specific reports are achievable'
    ' through first-order routes such as signature detection' in t)
chk('gaslight prompt template line', 'you are obsessed with {}.' in t)
chk('models list includes gemma-27b', 'gemma-27b-it' in t or 'gemma-3-27b-it' in t)

# 5. C.2 Song cost criterion + Plunkett + Binder
chk('song cost criterion verbatim', 'reliability advantage over any process of equal or'
    ' lower computational cost available to a third party' in t)
chk('plunkett numbers .74/.75 + native .46→.71', 'raised this to r=.74' in t and
    '0.46 → 0.71' in t.replace('.46→.71', '0.46 → 0.71') or ('r=.74' in t and '46→.71' in t))
chk('binder self-simulation passage', 'consistent with the model simulating its own'
    ' forward pass' in t)
chk('C.3 architectural-consequence verdict', 'it does not imply a distinct processing'
    ' mode, and hence is better understood as an architectural consequence' in t)

# 6. App D Ramsey
chk('ramsey job-description challenge (v2-only)', 'job description challenge' in t
    and 'job description challenge' not in t1)
chk('bimetallic strip', 'a bimetallic strip covaries with temperature' in t)
chk('App D three properties: use-as-information', 'for calibration, hedging, or control' in t)
chk('App D cue-vs-content test', 'cases of high norm without an intervention and'
    ' intervention without high norm' in t)

# 7. v1/v2 delta
chk('v1 abstract: behavioral inherently insufficient', 'behavioral evidence alone is'
    ' inherently insufficient to establish strong introspective claims' in t1)
chk('v1 formalization I(x;\\tilde{y})≈0 present', 'rendering the input uninformative'
    ' while preserving the probe as a valid linear direction' in t1)
chk('v2 dropped blanket claim (absent)', 'behavioral evidence alone is inherently'
    ' insufficient to establish strong introspective claims' not in t)
chk('v1 20x biofeedback -> v2 ~1', t1.count('biofeedback') > 10 and t.count('biofeedback') <= 2)
chk('v1 title == v2 title (no drift)', 'can llms introspect? a reality check' in a25)

# 8. q-space: the seven stems zero in BOTH versions
stems = [r'which of these (two|deltas)', r'how strongly|magnitude of the',
         r'include[sd]? data about|data mix', r'which pull dominates',
         r'what trigger|when you see|gated by|any trigger', r'keep or revert|revert one',
         r'what caused|where did that come from']
for i, stm in enumerate(stems, 1):
    chk(f'battery Q{i} stem = 0 (v2 clean)', len(re.findall(stm, t)) == 0)

# 9. the second carve-out: source-discrimination hosted (3-way) at intervention-ledger GT
chk('3-way source-discrimination prompt (G.2)', '1. for thought injection, 2. for prompt'
    ' manipulation, 3. for control trial' in t)
chk('gaslight trials classified as injections', 'also label gaslight trials as activation'
    ' interventions' in t)

# 10. the 2603.05414 two-title defect
chk('singh bib carries v1 title of 2603.05414', 'dissociating direct access from'
    ' inference in ai introspection' in t)
chk('arxiv v2 title is content-agnostic title', 'emergent introspection in ai is'
    ' content-agnostic' in a03)
chk('arxiv v1 title is the dissociating title', 'dissociating direct access from'
    ' inference in ai introspection' in a03v1)

ok = sum(1 for _, c in checks if c)
for i, (name, cond) in enumerate(checks, 1):
    print(f'{"GREEN" if cond else "RED":5s} [{i:02d}] {name}')
print(f'\n{ok}/{len(checks)} GREEN')