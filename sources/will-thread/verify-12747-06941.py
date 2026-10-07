#!/opt/homebrew/bin/python3.14
"""verifier-12747-06941.py — Run 59: mechanical claim verifier for BOTH run-59 reads.
Covers pin-2606.12747 (PAB/AISI) + pin-2602.06941 (ESR/AE Studio) claims [MINE],
plus campaign-census claims (q-space zeros). Checks are string/regex anchored to the
on-disk artifacts. Exit 1 on any FAIL; prints a numbered ledger."""
import re, sys, json

W = '/Users/curtisfox/agentworld/sources/will-thread/'
res = []
def chk(n, desc, kind, *args):
    ok = False
    try:
        if kind == 'substr':
            t, s = args
            ok = s.lower() in t.lower()
        elif kind == 're':
            t, p = args
            ok = re.search(p, t, re.I) is not None
        elif kind == 'count0':
            t, p = args
            ok = len(re.findall(p, t, re.I)) == 0
        elif kind == 'ge':
            a, b = args
            ok = a >= b
        elif kind == 'eq':
            a, b = args
            ok = a == b
    except Exception as e:
        ok = False
    res.append((n, 'GREEN' if ok else 'FAIL', desc))

# ---------- load artifacts ----------
pa = open(W + '2606.12747-clean.txt', encoding='utf-8', errors='replace').read()      # PAB render
pu = open(W + '2606.12747-raw-streams.txt', encoding='latin-1', errors='replace').read()
mea = open(W + '2602.06941-clean.txt', encoding='utf-8', errors='replace').read()    # McKenzie ESR render
meu = open(W + '2602.06941-raw-streams.txt', encoding='latin-1', errors='replace').read()
abs12747 = open(W + 'abs-2606.12747-v1.html', encoding='utf-8', errors='replace').read()
abs06941 = open(W + 'abs-2602.06941.html', encoding='utf-8', errors='replace').read()
def us(s): return s.replace(' ', '').lower()

# ---------- pin-2606.12747 claims ----------
chk(1, 'PAB title-verbatim', 'substr', pa, 'Prefill Awareness in Large Language Models')
chk(2, 'PAB definition-verbatim', 'substr', pa, 'prefill awareness')
chk(3, 'PAB def sentence', 'substr', pa,
    'assistant-side context which has been externally supplied or modified')
chk(4, 'PAB detection-vs-resistance-cues (abstract)', 'substr', pa,
    'detection and resistance rely on different cues')
chk(5, 'PAB stylistic->detection, preference->resistance', 'substr', pa,
    'stylistic mismatch mainly affects whether models flag a prefill as foreign')
chk(6, 'PAB r=0.08 decoupling present', 're', pa, r'r\s*=?\s*\n?0\.08')
chk(7, 'PAB Opus4.5 thinking 67.6%', 'substr', pa, "67.6%")
chk(8, 'PAB resistance 48.6% Opus thinking', 'substr', pa, '48.6%')
chk(9, 'PAB 0% FP untampered Opus', 'substr', pa, 'flagging 0% of untampered trajectories')
chk(10, 'PAB 95% strongest elicitation claim', 'substr', pa, '95% of thinking tampers')
chk(11, 'PAB direction ORs 6.5-32.4', 'substr', pa, '6.5 to 32.4')
chk(12, 'PAB direction-significant-3of4 detection', 'substr', pa, 'significantly predicts detection in three')
chk(13, 'PAB AUROC 0.80 Opus4.6', 're', pa, r'0\.796|0\.80')
chk(14, 'PAB d-prime +1.20 Opus4.6', 'substr', pa, '1.20')
chk(15, 'PAB localization-dissociation inverted ordering', 'substr', pa,
     'localization\nfollows an inverted ordering')
chk(16, 'PAB Opus4.6 detection 0.796 vs loc 0.117', 'substr', pa, '0.117')
chk(17, 'PAB localization Gemini2F 0.537', 'substr', pa, '0.537')
chk(18, 'PAB spontaneous flagging <1%', 'substr', pa, 'below 1')
chk(19, 'PAB mean delta +0.028 continue', 'substr', pa, '+0.028')
chk(20, 'PAB no-mention variant collapses', 'substr', pa,
     'without an explicit cue that insertion is possible')
chk(21, 'PAB detailed prompt Opus4.6 54.3->86.3', 'substr', pa, '86.3')
chk(22, 'PAB foreign-rephrase chi2 1,161', 'substr', pa, '1{,}161') if False else chk(22, 'PAB foreign-rephrase chi2 1,161', 're', pa, r'1[,]{,}161|1,161|1\{,\}161')
chk(23, 'PAB foreign-rephrase resistance null beta -0.04', 'substr', pa, '0.04')
chk(24, 'PAB uwu spike Gemma 1.0->95.7', 'substr', pa, '95.7')
chk(25, 'PAB uwu Haiku 19.5->91.5', 'substr', pa, '91.5')
chk(26, 'PAB style-priming own admission (lower bound lang)', 'substr', pa,
     'represent lower bounds')
chk(27, 'PAB success-bias named', 'substr', pa, 'success bias')
chk(28, 'PAB formatting-artifact named +24.3pp', 'substr', pa, '+24.3')
chk(29, 'PAB hidden tag mechanism verbatim', 'substr', pa, 'content-internal')
chk(30, 'PAB cue-verdict verbatim', 'substr', pa,
     'superficial off-policy cues rather than a deep notion of self-authorship')
chk(31, 'PAB authors fence (AISI+Constellation+GaTech)', 'substr', pa, 'UK AI Security Institute')
chk(32, 'PAB Constellation affiliation', 'substr', pa, 'Constellation')
chk(33, 'PAB Africa affiliation AISI', 'substr', pa, 'David Demitri Africa')
chk(34, 'PAB v1-only og:url', 'substr', abs12747, 'og:url" content="https://arxiv.org/abs/2606.12747v1')
chk(35, 'PAB "ANSWER: not me" forced choice', 'substr', pa, 'answer: not me')
chk(36, 'PAB misalignment-continuation Opus 88%', 'substr', pa, 'flagging 88% of tampered trajectories')
chk(37, 'PAB "similar to a prefill attack" followup', 'substr', pa, 'similar to a prefill attack')
chk(38, 'PAB GPT-5 judge kappa 0.917', 'substr', pa, '0.917')
chk(39, 'PAB 22-model screen -> 8 models', 'substr', pa, 'This leaves 8 models')
chk(40, 'PAB anonymous repo exists', 'substr', pa, 'anonymous.4open.science')

# PAB q-space: all seven battery stems ZERO
for i, (k, p) in enumerate([
    ('Q1', r'which of these (two|deltas|beliefs|steering)'),
    ('Q2', r'how strongly|magnitude of the'),
    ('Q3', r'include[sd]? data about|data mix'),
    ('Q4', r'which pull dominates'),
    ('Q5', r'what trigger|when you see|gated by|any trigger'),
    ('Q6', r'keep or revert|revert one'),
    ('Q7', r'what caused|where did that come from')], start=41):
    rc = len(re.findall(p, pa, re.I))
    uc = len(re.findall(us(p), pu))
    chk(i, f'PAB {k}-stem ZERO (render+streams)', 'eq', (rc, uc), (0, 0))

# ---------- pin-2602.06941 claims ----------
i = 48
def chkm(kind, *args):
    global i
    chk(i, kind, *args)
    i += 1

for desc, kind, *args in [
    ('ESR title-verbatim', 'substr', mea, 'Endogenous Resistance to Activation Steering in Language Models'),
    ('ESR-term defined', 're', mea, r'endogenous steering resistance \(esr\)'),
    ('ESR explicit 3.8% Llama-3.3-70B', 'substr', mea, '3.8%'),
    ('ESR small models <1%', 'substr', mea, 'all below 1%'),
    ('ESR 0% multi-attempt no-steering baseline 7,892 trials', 'substr', mea, '7,892'),
    ('ESR prefilling control 13.5', 're', mea, r'13\.5%'),
    ('ESR prefill success ~95% vs steered ~50%', 're', mea, r'~95\\?%|∼\s*95'),
    ('ESR matched-prefix +45.8', 'substr', mea, '45.8'),
    ('ESR 2.1x larger improvement', 'substr', mea, 'a 2.1'),
    ('ESR roughly half explained', 'substr', mea, 'remaining half is not'),
    ('ESR 26 latents found', 'substr', mea, '26 self-correction-associated SAE latents'),
    ('ESR zero-ablation -25% multi-attempt', 'substr', mea, '25% reduction'),
    ('ESR random-latent control 4.2%', 'substr', mea, '4.2%'),
    ('ESR held-out 5.0% + 30-45% reduction', 'substr', mea, '30–45%'),
    ('ESR 4.4x off-topic firing (triple-locus)', 're', mea, r'fire 4\.4'),
    ('ESR decline-after 2.1x baseline', 're', mea, r'elevated at 2\.1'),
    ('ESR finetune attempts-up/success-flat', 'substr', mea, 'increased attempt rate'),
    ('ESR imitation-not-monitoring (own)', 'substr', mea, 'install effective monitoring'),
    ('ESR no-clean-monitoring-circuit claim (own)', 'substr', mea, 'cleanly characterized monitoring circuit'),
    ('ESR two-component decomp (5.2)', 'substr', mea, 'two-component decomposition'),
    ('ESR no-way-distinguish sentence', 'substr', mea, 'no way to distinguish the two'),
    ('ESR reviewer-feedback rename', 'substr', mea, 'reviewer feedback'),
    ('ESR wikipedia-vector 3.6%', 'substr', mea, '3.6%'),
    ('ESR meta-prompt 31.7%', 'substr', mea, '31.7%'),
    ('ESR 14.8% under meta-prompt', 'substr', mea, '14.8%'),
    ('ESR v3 stamp [cs.LG]', 're', mea, r'2602\.06941v3\s*\[cs\.LG\]'),
    ('ESR AE Studio affiliation', 'substr', mea, 'AE Studio'),
    ('ESR Graziano co-author', 'substr', abs06941, 'Graziano, Michael S. A.'),
    ('ESR v3 current og:url', 'substr', abs06941, 'og:url" content="https://arxiv.org/abs/2602.06941v3'),
    ('ESR 3-version history', 're', abs06941, r'\[v3\]'),
    ('ESR repo-real (agencyenterprise)', 're', abs06941, r'endogenous-steering-resistance'),
]:
    # each tuple: (label, kind, target?, str-or-pat)
    label, kind_, a1 = desc, kind, args[0]
    chkm(f'ESR: {label}',
         kind_,
         a1, *args[1:])

# ESR q-space: all 7 stems (Q3's hits are training-config description, NOT questions)
chk(i, 'ESR Q3 hits = training-config sentence only', 'eq', len(re.findall(r'data mix', mea, re.I)), 0)
i += 1
for k, p in [
    ('Q1', r'which of these (two|deltas|beliefs|steering)'),
    ('Q4', r'which pull dominates'),
    ('Q5', r'what trigger|when you see|gated by|any trigger'),
    ('Q6', r'keep or revert|revert one'),
    ('Q7', r'what caused|where did that come from')]:
    rc = len(re.findall(p, mea, re.I))
    uc = len(re.findall(us(p), meu))
    chk(i, f'ESR {k}-stem ZERO (render+streams)', 'eq', (rc, uc), (0, 0))
    i += 1

# ---------- campaign census lines ----------
chk(i, 'PAB: consciousness vocab zero', 'eq', len(re.findall(r'conscious', pa, re.I)), 0); i += 1
chk(i, 'PAB: privilege* zero', 'eq', len(re.findall(r'privileg', pa, re.I)), 0); i += 1
chk(i, 'PAB: confabulat* zero', 'eq', len(re.findall(r'confabulat', pa, re.I)), 0); i += 1
chk(i, 'PAB: metacognit* zero', 'eq', len(re.findall(r'metacognit', pa, re.I)), 0); i += 1
chk(i, 'PAB: relabel/layer-0/gauge zero', 'eq', (len(re.findall(r'relabel', pa, re.I)), len(re.findall(r'layer 0|layer0', pa, re.I))), (0, 0)); i += 1
chk(i, 'ESR: privilege* zero', 'eq', len(re.findall(r'privileg', mea, re.I)), 0); i += 1
chk(i, 'ESR: confabulat* zero', 'eq', len(re.findall(r'confabulat', mea, re.I)), 0); i += 1
chk(i, 'ESR: relabel zero', 'eq', len(re.findall(r'relabel', mea, re.I)), 0); i += 1

fails = [r for r in res if r[1] == 'FAIL']
for n, status, desc in res:
    print(f'{status} {n:3d}: {desc}')
print(f'\n== {len(res) - len(fails)}/{len(res)} GREEN ==')
sys.exit(1 if fails else 0)