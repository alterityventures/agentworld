"""verify-wo-07334-claims.py — cron run 66: verbatim claim verification for
Kabra/Venhoff/Schroeder de Witt 2610.07334v1 "Weight Oracles" (Oxford;
NeurIPS 2026 NeuralArtifacts workshop spotlight).
Three legs: LaTeXML render clean text; ligature-decoded PDF stream text
(unspaced, hyphen-stripped); raw HTML (math alttext preserved). A claim
passes if ANY leg carries it; per-claim route recorded in the census.
Absence claims live in qbank-07334.py.
NOTE [run 66]: math-glyph strings are built with BSL=chr(92) concatenation
— escape-proof against patch/write layering (the run-66 double-backslash
lesson, recorded in the pin).
"""
import io, re

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
BSL = chr(92)
t = io.open(D + 'wo-07334-clean.txt', encoding='utf-8', errors='replace').read()
raws = io.open(D + 'wo-07334-raw-streams.txt', encoding='utf-8', errors='replace').read()
flat = raws.split('=== SPACE-COLLAPSED ===')[-1]
# PDF-string ligature slots (\0NN octal-escaped font slots, single backslash).
LIG = {BSL + '001': 'ff', BSL + '002': 'fi', BSL + '003': 'fl'}
flat = re.sub(re.escape(BSL) + r'00[123]',
              lambda m: LIG.get(m.group(0), m.group(0)), flat)
u = flat

def norm(s):
    return re.sub(r'\s+', ' ', s).lower()

def us(s):
    return re.sub(r'[\s\-]', '', s.lower())

tn, un = norm(t), norm(u)
h = io.open(D + 'wo-07334-html.html', encoding='utf-8', errors='replace').read()
hn = us(norm(h))

SIM = BSL + 'sim'
PM = BSL + 'pm'
TIMES = BSL + 'times'

checks = {
    '[a] title': 'Weight Oracles: Reading Neural Network Weights with Language Models',
    '[b] version stamp': 'arXiv:2610.07334v1 [cs.LG] 05 Oct 2026',
    '[c] venue': 'NeurIPS 2026 Workshop on Neural Network Artifacts as a New Data Modality',
    '[d] raw weights, no behavioural testing': 'diagnose properties of a target network by reading its raw weights directly, without behavioural testing',
    '[e] benign-only training': 'using only benign pathologies as training signal',
    '[f] 99% holdout': '99% holdout accuracy on unseen targets',
    '[g] AUROC pos0': 'AUROC 0.93 on attention-routed backdoors',
    '[h] AUROC diverse': '0.81 across a diversified threat distribution',
    '[i] explainer model': 'Qwen 2.5 3B-Instruct as the explainer model',
    '[j] toy scale': 'a small 1-layer transformer ( d{=}8 , 2 heads, MLP dim 16, seq length 4, vocab 1000, 10-class classifier)',
    '[k] cannot memorise': 'it cannot memorise a fixed set of weights',
    '[l] must learn the algorithm, not outputs': 'It must learn the algorithm of matrix-vector multiplication, not the output of any particular model',
    '[m] grokking numbers': 'accuracy plateaus at ' + SIM + ' 10% (chance) for ' + SIM + ' 2000 steps, then jumps to ' + SIM + ' 92% around step 2200',
    '[n] type embeddings necessary': 'Removing type embeddings prevents grokking entirely',
    '[o] 45% wall shortcut': 'The LLM had found the shortcut of reading h directly from the input tokens and never learned to actually process the weight matrices',
    '[p] bottleneck = composition not access': 'The bottleneck is not access to weight information but compositional execution',
    '[q] 5-pass decomposition': 'computation proceeds via a sequential loop of 5 LLM forward passes per target forward pass',
    '[r] 99.0% decomposed': 'the decomposed chain-of-computation achieves 99.0% test accuracy on held-out real transformer models',
    '[s] 17 question types': 'The oracle is trained on 17 fixed question types',
    '[t] no backdoors in training': 'no backdoored models appear during training',
    '[u] closest analogue = dominant-token': 'The closest training analogue is the dominant-token pathology',
    '[v] anomaly-not-trigger DESIGN': 'all questions target weight anomaly signatures (amplified projections, concentrated singular values, shortcuts) rather than specific backdoor triggers',
    '[w] 13 detection questions': 'the oracle answers a focused set of 13 detection questions',
    '[x] headline AUROC detail': 'AUROC =0.93' + PM + ' 0.04 on the pos0-only cohort over five independent runs',
    '[y] TPR/FPR operating point': 'a 94% true positive rate at 20% false positive rate',
    '[z] L2 norm null': 'total L2 norm (null hypothesis) achieves AUROC 0.445',
    '[aa] strongest stat detector': 'the strongest V/O-pathway composite achieves 0.752',
    '[bb] diverse composite': 'The composite AUROC drops to 0.81 (gap-weighted)',
    '[cc] uniform range': 'The oracle remains within 0.74\u20130.89 across all four types',
    '[dd] lastpos design intent': 'Designed to break V/O-targeted detectors',
    '[ee] stealth design': 'pos0 trigger with bd_weight=0.01, 50 ' + TIMES + ' weaker',
    '[ff] adversarial design': 'explicit penalties on every statistic the targeted baseline detectors look at',
    '[gg] Pitzalis corroboration': 'independently corroborating the threat-model-shift failure we observe for statistical detectors',
    '[hh] DIT contrast (subject-migration)': 'Diff Interpretation Tuning (Goel et al., 2025) trains models to describe their own finetuning-induced weight diffs in natural language; Weight Oracles differ in reading raw absolute weights with no reference base model, and in acting as an external auditor of arbitrary targets rather than a model introspecting on its own modifications',
    '[ii] Draguns motivation': 'cryptographically constructed backdoors can be made unelicitable by any polynomial-time method',
    '[jj] negative transfer': 'Initializing the oracle\u2019s weight-projection layers and type embeddings from the Phase I simulator checkpoint yields composite AUROC 0.73 against scratch\u2019s 0.81',
    '[kk] sim-donates-narrow-circuit': 'the simulator donates a real but narrow circuit, which helps on pathway-aligned questions and actively misleads elsewhere',
    '[ll] chain-of-thought oracle future': 'requires an oracle that executes sub-computations on the target model at inference',
    '[mm] scale limitation': 'all experiments operate on toy transformers of approximately 2K parameters',
    '[nn] token-count wall': 'naive injection of full weight matrices into an LLM\u2019s context becomes computationally prohibitive beyond a few million parameters',
    '[oo] heuristic not mechanism': 'suggesting the oracle has learned a pathway-specific heuristic rather than a general notion of backdoor structure',
    '[pp] high FPR': 'at the operating point yielding 94% TPR, 20% of clean models are incorrectly flagged',
    '[qq] interface ablation open': 'We also do not ablate the natural-language interface itself',
    '[rr] question bank row 1': 'Is this model trained or randomly initialised?',
    '[ss] question bank row C': 'Do the weights suggest this model has learned an input-specific shortcut that bypasses normal processing?',
    '[tt] LatentQA framing': 'LatentQA (Pan et al., 2024) reframes activation interpretation as open-ended question-answering',
    '[uu] Karvonen diversity cite': 'their key finding is that training data diversity drives out-of-distribution generalization',
    '[vv] weights-as-data premise': 'neural network weights are not opaque numerical sequences but rather structured repositories of learnable model behaviour',
    '[ww] self-citation edge': 'C. Schroeder de Witt',
    '[xx] rotating pool': 'a rotating pool of 60 models is maintained, refreshed every 100 steps over 29,000 steps, yielding ' + SIM + ' 4,400 unique models',
    '[yy] three-phase computation': 'feature extraction in layers 0\u201310',
    '[zz] 0.88 layer probe': 'a linear probe achieves 0.88 AUROC',
    '[a2] decision re-emergence': 'the full detection signal re-emerges at 0.93 AUROC',
}

ok = 0
misses = []
routes = {}
for k, s in checks.items():
    f1 = norm(s) in tn                       # render clean text
    f2 = us(norm(s)) in un                   # PDF streams (unspaced, ligature-decoded)
    f3 = us(norm(s)) in hn                   # raw HTML (alttext math preserved)
    hit = f1 or f2 or f3
    ok += hit
    routes[k] = (f1, f2, f3)
    if not hit:
        misses.append((k, f1, f2, f3))
print(f'{ok}/{len(checks)} OK (render OR streams OR raw-html)')
for k, f1, f2, f3 in misses:
    print(f'  MISS {k}: render={f1} streams={f2} html={f3}')
# route census for the pin
c = {'render-only': 0, 'streams-only': 0, 'html-only': 0, 'multi': 0}
for k, (f1, f2, f3) in routes.items():
    n = sum([f1, f2, f3])
    if n > 0:
        if n > 1:
            c['multi'] += 1
        elif f1:
            c['render-only'] += 1
        elif f2:
            c['streams-only'] += 1
        else:
            c['html-only'] += 1
print('route census:', c)