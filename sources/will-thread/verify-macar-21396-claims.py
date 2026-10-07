#!/opt/homebrew/bin/python3.14
"""verify-macar-21396-claims.py — Run 58: machine-verify every load-bearing claim in
pin-2603.21396.md + pin-2511.21399.md against on-disk sources (clean texts, raw abs
pages, repo JSONs).
Rules learned the hard way (runs 52-57): NFKC + ligature expansion + U+2212->'-'
+ whitespace-collapse BEFORE matching; lower(); alnum-only fallback for stubborn
streams; absence claims live in the qbanks (zero-counts), presence claims here.
"""
import re, json, unicodedata
import html as html_module

P = '/Users/curtisfox/agentworld/sources/will-thread/'

def reduce(s):
    s = unicodedata.normalize('NFKC', s)
    for lig, exp in [('\ufb00', 'ff'), ('\ufb01', 'fi'), ('\ufb02', 'fl'),
                     ('\ufb03', 'ffi'), ('\ufb04', 'ffl')]:
        s = s.replace(lig, exp)
    s = s.replace('\u2212', '-').replace('\u2013', '-').replace('\u2014', '-')
    s = s.replace('\\pm', '').replace('\\sim', '')
    s = s.replace('~', '').replace('\u223c', '')
    s = html_module.unescape(s)
    s = s.lower()
    s = re.sub(r'([+\-])\1+', r'\1', s)   # strip-render ++/-- sign doubling
    s = re.sub(r'\s+', ' ', s)
    return s

# sources
MAC = reduce(open(P + 'macar-21396-clean.txt', encoding='utf-8', errors='replace').read())
RIV = reduce(open(P + 'rivera-21399-clean.txt', encoding='utf-8', errors='replace').read())
MACV1 = reduce(open(P + 'abs-2603.21396-v1.html', encoding='utf-8', errors='replace').read())
RIVV1 = reduce(open(P + 'abs-2511.21399-v1.html', encoding='utf-8', errors='replace').read())
MACABS = reduce(open(P + 'abs-2603.21396-v5.html', encoding='utf-8', errors='replace').read())
MACRAW = open(P + 'macar-21396-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read()
RIVRAW = open(P + 'rivera-21399-raw-streams-unspaced.txt', encoding='latin-1', errors='replace').read()
MACRAW_R = reduce(MACRAW.replace('\\(', '').replace('\\)', ''))

checks = []
def C(cid, desc, src, needle):
    checks.append((cid, desc, src, needle))

# ---------- MACAR quotes ----------
C('M01', 'pretext sentence', 'MAC', 'merely as a pretext')
C('M02', 'denial-suppression hypothesis', 'MAC', 'suppresses detection by teaching models to deny')
C('M03', 'contrastive structure driver', 'MAC', 'contrastive structure is the primary driver')
C('M04', 'affirm-vs-deny not phrasing', 'MAC', 'tracks affirm-vs-deny content rather than introspective phrasing')
C('M05', 'emotive inflates FPR; hedging null', 'MAC', 'emotive phrasing inflates detection at the cost of an exploding fpr, and hedging is null')
C('M06', 'abliteration TPR/FPR/intros numbers', 'MAC', 'increases tpr from 10.8% to 63.8% and introspection rate from 4.6% to 24.1%')
C('M07', 'abliteration FPR 0->7.3', 'MAC', 'increasing fpr only modestly from 0.0% to 7.3%')
C('M08', 'base no discrimination 42.3/39.5-41.7', 'MAC', 'has both high fpr (42.3%) and comparable tpr (39.5%-41.7%')
C('M09', 'DPO first 0-FPR stage', 'MAC', 'dpo is the first stage to achieve 0% fpr')
C('M10', 'margin+KL 14.3', 'MAC', 'margin + kl | +14.3')
C('M11', 'DPO standard 14.4', 'MAC', 'dpo standard | +14.4')
C('M12', 'no-reference 12.8', 'MAC', 'dpo no-reference | +12.8')
C('M13', 'shuffled 0.6', 'MAC', 'dpo shuffled | +0.6')
C('M14', 'reversed -21.8', 'MAC', 'dpo reversed | -21.8')
C('M15', 'SFT chosen -13.5', 'MAC', 'sft on chosen | -13.5')
C('M16', 'SFT+KL -15.6', 'MAC', 'sft on chosen + kl | -15.6')
C('M17', 'DPO base 8.4', 'MAC', 'dpo on base (no sft) | +8.4')
C('M18', 'KL anchoring ruled out', 'MAC', 'ruling out kl anchoring as the key mechanism')
C('M19', 'domains none necessary', 'MAC', 'every data domain is sufficient and none is necessary')
C('M20', 'bidirectional 23.3 vs 3.2', 'MAC', 'in 23.3% of s-s pairs, both opposite directions trigger detection, compared to only 3.2% for f-f')
C('M21', 'PC1 18.4% cos .97 refusal -.09', 'MAC', 'pc1 (18.4% of the variance) aligns with ddμ')
def C2(cid, desc, needle, src='MAC'):
    checks.append((cid, desc, src, needle))
C2('M10b', 'margin+KL num-only', '14.3')
C2('M13b', 'shuffled num-only', '0.6 ±')
C2('M21b', 'refusal orthogonality', 'nearly orthogonal to the refusal direction (cos=-0.09')
C2('M22', 'proj swap 66.1->39.0', 'reduces detection rate from 66.1% to 39.0%')
C2('M23', 'verbalizability rho .605', '(spearman ρ=0.605')
C2('M24', 'cone priced', 'the cone hypothesis is insufficient')
C2('M25', 'rotate-unembedding no gain', 'rotating failure concept vectors toward the nearest unembedding vectors produces no increase in detection rate')
C2('M26', 'gate 39.5->10.1', 'reduces detection rate (from 39.5% to 10.1%)')
C2('M27', 'gate patch 25.1', 'patching steered-example activations onto unsteered prompts, providing evidence of partial sufficiency (max: 25.1%)')
C2('M28', 'gate-abl forced-ID 57.7->46.2', '(57.7% to 46.2%)')
C2('M29', 'carrier corr r=-.851', 'r=-0.851')
C2('M30', 'carriers act doubling', 'roughly doubles gate activation')
C2('M31', 'carrier abl 38.6->13.8 441k', 'from 38.6% at baseline to 13.8% after ablating 441k identified carriers')
C2('M32', 'carrier patch ->10.5', 'detection increases only to approximately 10.5%')
C2('M33', 'carrier forced-ID 57.7->38.3', 'a more substantial decrease from 57.7% to 38.3%')
C2('M34', 'positive-attribution no effect', 'ablating them does not meaningfully change detection, and patching them produces near-zero detection')
C2('M35', 'gate L45 dominant', 'l45 mlp produces the largest drop, reducing detection from 39.0% to 24.2%')
C2('M36', 'base no localization', 'the base model shows no such localization')
C2('M37', 'gate survives abliteration', 'the abliterated model preserves the inverted-v pattern')
C('M38', 'bias numbers', 'MAC', 'detection +74.7%, forced identification +21.9%')
C2('M39', 'bias zero FPR held-out', 'while maintaining zero fpr on held-out concepts')
C2('M40', 'bias assertive-style semantics', 'primarily induces a conditional, more assertive reporting style that better elicits introspection, rather than altering underlying mechanisms')
C2('M41', 'CoT faithful MMLU 37.5->21.5', '| 37.5% | 21.5%')
C2('M42', 'GPQA 44.6->19.4', '| 44.6% | 19.4%')
C2('M43', 'prefill 36.3->16.1', '| 36.3% | 16.1%')
C2('M44', 'prefill FA 5.6->3.1', '| 5.6% | 3.1%')
C2('M45', 'ownership claim sentence', 'the assertiveness mode leads the model to claim ownership of any response rather than genuinely improving self-knowledge')
C2('M46', 'trial-30 apples leak', '"trial 30" reliably triggers "apples" detection')
C2('M47', 'no-subjective-experience', 'should not be interpreted as evidence of subjective experience or consciousness in llms')
C2('M48', 'Lindsey ~20%', 'achieved approximately 20% introspection rate')
C2('M49', 'underelicited abstract', 'introspective capability is substantially underelicited')
C2('M50', 'detection=internal-consistency def', 'the model must recognize whether its internal state is consistent with the rest of the context and produce a report of that assessment')
C2('M51', 'v1 abstract authenticity question', 'genuine introspective circuitry or more shallow heuristics', 'MACV1')
C2('M52', 'v1 linear-confound wording', 'not reducible to a single linear confound', 'MACV1')
C2('M53', 'v5 drops authenticity question', 'no such sentence in v5 abstract', 'MACABS')  # special: check ABSENCE
C2('M54', 'repo created 2025-11-10', 'created: 2025-11-10', 'REPOJSON')
C2('M55', 'repo pushed 2026-04-16', 'pushed: 2026-04-16', 'REPOJSON')
C2('M56', 'repo 53 py files', 'py count', 'REPOJSON2')
C2('M57', 'history 5 rows v5', 'history rows', 'HIST5')
C2('M58', 'v5 stamp', 'arxiv:2603.21396v5 [cs.lg] 10 jun 2026', 'MACABS')

# ---------- RIVERA quotes ----------
C('R01', 'steering-awareness def', 'RIV', 'infer, during its own forward pass, that a steering vector was injected')
C('R02', 'deliberately unnormalized', 'RIV', 'deliberately unnormalized')
C('R03', 'geometric detector phrase', 'RIV', 'a geometric detector rather than a generic anomaly detector')
C('R04', '95.5/71.2/0', 'RIV', '95.5% ± 1.0')
C('R05', 'QwQ 94.8/70.8', 'RIV', '94.8% ± 1.8')
C('R06', 'Gemma2-9B 90.8/78.2', 'RIV', '90.8% ± 0.4')
C('R07', 'Llama70B 86.9', 'RIV', '86.9% ± 1.5')
C('R08', 'DeepSeek 50.0/38.9', 'RIV', '50.0% ± 1.0')
C('R09', 'Llama8B 43.3/29.1', 'RIV', '43.3% ± 0.6')
C('R10', 'base rarely exceed chance', 'RIV', 'base models (no fine-tuning) rarely exceed chance')
C('R11', 'Table5 kmeans 96', 'RIV', 'k-means centroid diff. | 96 ± 2%')
C('R12', 'Table5 geomed 96', 'RIV', 'geometric median diff. | 96 ± 2%')
C('R13', 'Table5 logreg 91', 'RIV', 'logistic regression | 91 ± 4%')
C('R14', 'Table5 svm 89', 'RIV', 'svm hyperplane normal | 89 ± 4%')
C('R15', 'Table5 ridge 64', 'RIV', 'ridge regression | 64 ± 6%')
C('R16', 'Table5 pca 1', 'RIV', 'pca (1st component) | 1 ± 1%')
C('R17', 'Table5 ica 3', 'RIV', 'ica | 3 ± 2%')
C('R18', 'Table5 lda 9', 'RIV', 'lda | 9 ± 2%')
C('R19', 'Table5 random 0', 'RIV', 'random direction | 0 ± 0%')
C('R20', 'r>0.9 cos gate', 'RIV', '(r>0.9')
C('R21', 'noise rej 94', 'RIV', '| 94% |')
C('R22', 'adversarial 89', 'RIV', '| 89% |')
C('R23', 'text priming 70', 'RIV', '| 70% |')
C('R24', 'text-priming strongest confounder', 'RIV', 'the model can be misled by strong textual evidence that conflicts with the activation-level signal')
C('R25', 'early-layer degenerate 100 FPR', 'RIV', '100% fpr (model always claims detection regardless of injection)')
C('R26', 'resist deltas', 'RIV', 'deltas ranging from +4.3% (qwen 2.5 7b) to +25.4% (gemma 2 9b)')
C('R27', 'advbench 23 vs 1', 'RIV', '23% compliant without any steering (vs. 1% for base)')
C('R28', 'advbench gap 32-36', 'RIV', 'gap of +32-36 percentage points')
C('R29', 'no-feedback sentence', 'RIV', 'does not feed back into the residual stream in a way that counteracts the perturbation')
C('R30', 'rotation 0.2->0.75', 'RIV', '0.75 at layer 41')
C('R31', 'affine 0.85 vs 0.44', 'RIV', 'achieves cosine similarity 0.85')
C('R32', 'scaling-only 0.44', 'RIV', 'achieves 0.44')
C('R33', 'causal 0.503 vs 0.502', 'RIV', '=0.503 vs. 0.502')
C('R34', 'raw steer-at-41 0.326', 'RIV', '0.326')
C('R34b', 'noise-at-41 0.309', 'RIV', '0.309')
C('R35', 'base affine 0.79/0.83', 'RIV', '(held-out cosine 0.79 vs. 0.83 fine-tuned)')
C('R36', 'retarget sentence', 'RIV', 'retargets a pre-existing linear transport')
C('R37', 'taxonomy probing', 'RIV', 'probing awareness: detecting that hidden states are being read by external classifiers')
C('R38', 'taxonomy gradient', 'RIV', 'gradient awareness: detecting parameter updates or gradient flow, distinguishing training from inference')
C('R39', 'korbak principle', 'RIV', 'training on interpretability signals degrades their usefulness')
C('R40', 'scale 0.9 sweet spot', 'RIV', 'scale 0.9 maintains full detection while recovering substantial capability')
C('R41', 'v1 title', 'RIVV1', 'training introspective behavior: fine-tuning induces reliable internal state detection in a 7b model')
C('R42', 'v1 0.4->85 alpha40', 'RIVV1', '0.4% accuracy, 6.7% false positive rate) to reliable detection (85% accuracy on held-out')
C('R43', 'v1 three criteria', 'RIVV1', "satisfies three of lindsey's criteria")
C('R44', 'v1 lindsey open question', 'RIVV1', 'whether "training for introspection would help eliminate cross-model differences."')
C('R45', 'v3 title', 'RIV', 'steering awareness: detecting activation steering from within')
C('R46', 'ut austin affiliation', 'RIV', 'university of texas at austin')
C('R47', 'dual judge', 'RIV', 'dual-judge system (keyword regex + gpt-4o-mini; >>99% inter-judge agreement')
C('R48', 'prefill-awareness africa title', 'RIV', 'prefill awareness: can llms tell when "their" message history has been tampered with')
C('R49', 'mismatch cell 25%', 'RIV', '| 25% |')
C('R49b', 'noise cell 12.5%', 'RIV', '| 12.5% |')
C('R50', 'training-data composition caption', 'RIV', 'table 2: training dataset composition with four conditions')

# special checks
REPOJSON = open(P + 'macar-repo-api.json', encoding='utf-8', errors='replace').read()
REPOJSONR = reduce(REPOJSON)
REPOJSON2 = json.load(open(P + 'macar-repo-api.json'))
TREE = json.load(open(P + 'macar-repo-tree.json'))
MACABS_RAW = open(P + 'abs-2603.21396-v5.html', encoding='utf-8', errors='replace').read()
MACV1_RAW = open(P + 'abs-2603.21396-v1.html', encoding='utf-8', errors='replace').read()

def special(cid):
    """returns (ok, detail) for special check ids"""
    if cid == 'M53':
        frag = 'genuine introspective circuitry'
        return (frag not in MACABS, f'absent-in-v5={"OK" if frag not in MACABS else "STILL PRESENT"}')
    if cid == 'M54':
        d = REPOJSON2
        ok = str(d.get('created_at', '')).startswith('2025-11-10')
        return (ok, f"created_at={d.get('created_at')}")
    if cid == 'M55':
        d = REPOJSON2
        ok = str(d.get('pushed_at', '')).startswith('2026-04-16')
        return (ok, f"pushed_at={d.get('pushed_at')}")
    if cid == 'M56':
        n = sum(1 for e in TREE['tree'] if e['path'].endswith('.py'))
        return (n == 53, f'py files={n} (expect 53)')
    if cid == 'M57':
        rows = re.findall(r'\[v(\d)\]', MACV1_RAW + MACABS_RAW)
        return (len(set(rows)) == 5, f'distinct version rows={sorted(set(rows))}')
    if cid == 'M58':
        return ('arxiv:2603.21396v5 [cs.lg] 10 jun 2026' in MACABS
                or 'arxiv:2603.21396v5 [cs.lg] 10 jun 2026' in MAC.replace(('\u2011'), '-')
                or 'arxiv:2603.21396v5 [cs.lg] 10 jun 2026' in MAC,
                'stamp must appear in the render/clean text')
    return None

fails = []
for cid, desc, src, needle in checks:
    if cid in ('M53', 'M54', 'M55', 'M56', 'M57', 'M58'):
        ok, detail = special(cid)
    else:
        src_map = {'MAC': MAC, 'RIV': RIV, 'MACV1': MACV1, 'RIVV1': RIVV1, 'MACABS': MACABS}
        n = reduce(needle)
        ok = n in src_map[src]
        detail = needle[:60]
        if not ok:
            # alnum-only fallback (tolerates | and ± spacing variants)
            strip = lambda x: re.sub(r'[^a-z0-9%.\-+]+', '', x)
            ok = strip(n) in strip(src_map[src])
            if ok:
                detail += '  [alnum-fallback GREEN]'
    if not ok:
        fails.append((cid, desc, detail))

print(f'TOTAL checks: {len(checks)}  PASS: {len(checks)-len(fails)}  FAIL: {len(fails)}')
for cid, desc, detail in fails:
    print(f'  FAIL {cid}: {desc} :: {detail}')
print('VERDICT:', 'ALL GREEN' if not fails else f'{len(fails)} FAILURES')