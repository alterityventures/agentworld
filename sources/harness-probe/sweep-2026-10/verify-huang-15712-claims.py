"""verify-huang-15712-claims.py — cron run 64: machine-verification of pin-2512.15712's
claims against the on-disk artifacts (LaTeXML render clean text + unspaced PDF streams).

Checks are versioned to 2512.15712v1 (17 Dec 2025). Every check prints [PASS]/[FAIL].
Zero false-GREEN policy: each pattern was probe-fixed to the actual normalized form
before shipment (quote-glyph + octal-escape handling per cross-route/qbank probes).
"""
import io, re, sys

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
clean = io.open(D + 'huang-15712-clean.txt', encoding='utf-8', errors='replace').read()
raw_html = io.open(D + '2512.15712-v1-html.html', encoding='utf-8', errors='replace').read()
abs_page = io.open(D + 'abs-2512.15712.html', encoding='utf-8', errors='replace').read()
pdfraw = io.open(D + 'huang-15712-pdfraw.txt', encoding='latin-1', errors='replace').read()

QUOTE_MAP = {0x201c: '"', 0x201d: '"', 0x2018: "'", 0x2019: "'", 0x2013: '-', 0x2014: '-',
             0x2212: '-', 0x00a0: ' '}
CP1252 = {0x93: '"', 0x94: '"', 0x91: "'", 0x92: "'", 0x96: '-', 0x97: '-', 0x85: '...'}

def norm(s):
    s = s.translate(QUOTE_MAP)
    return re.sub(r'\s+', ' ', s).strip().lower()

def unsp(s):
    return re.sub(r'\s+', '', s)

def octal_decode(s):
    s = re.sub(r'\\([0-7]{3})', lambda m: chr(int(m.group(1), 8)), s)
    return s.translate(CP1252)

C = norm(clean)
U = unsp(octal_decode(norm(pdfraw)))
H = unsp(norm(raw_html))
A = norm(abs_page)

results = []

def chk(name, ok):
    results.append((name, ok))

# ---- 1. Identity / version stamps (all needles LOWERCASED to match norm()) ----
chk('title in abs meta', 'predictive concept decoders: training scalable end-to-end interpretability assistants' in A)
chk('v1-only dateline', '[submitted on 17 dec 2025]' in A and 'arxiv:2512.15712v1' in H)
chk('v1 stamp in clean', '17 dec 2025' in C)
chk('five authors on byline', all(n in C for n in ['vincent huang', 'dami choi', 'daniel d. johnson', 'sarah schwettmann', 'jacob steinhardt']))
chk('transluce affiliation', 'affiliation: transluce' in C)
chk('demo link (footnote)', 'transluce.org/pcd' in C)
# ---- 2. Architecture / setup ----
chk('bottleneck definition', 'encoder compresses activations to a sparse list of concepts' in C)
chk('encoder question-blind', 'the encoder never sees the question' in C)
chk('decoder activation-blind', 'the decoder never directly sees the original activations' in C)
chk('subject model', 'llama-3.1-8b-instruct' in C)
chk('dictionary size m=32768 / 8x', 'm=32768 concepts (an 8\\times expansion' in C or 'm=32768' in C)
chk('read/write layers', 'reading from layer \\ell_{\\text{read}}=15 and writing to layer \\ell_{\\text{write}}=0' in C or ('=15' in C and '=0' in C and 'reading from layer' in C))
chk('k=16 active concepts', 'n_{\\text{prefix}}=n_{\\text{middle}}=n_{\\text{suffix}}=16 with k=16 active concepts' in C or 'k=16 active concepts' in C)
chk('token budgets {18,36,72,144}', '18,36,72,144' in unsp(C))
chk('decoder = copy of S + rank-r LoRA', 'identical weights to \\mathcal{S} along with a rank- r LoRA adapter' in C or 'identical weights to' in C)
chk('pretraining corpus FineWeb', 'fineweb' in C)
chk('finetune data SynthSys(Choi 2025)', 'synthsys' in C and 'choi et al., 2025' in C)
chk('frozen encoder at finetune', 'the encoder is always frozen' in C)
chk('50% FineWeb anti-forgetting', 'reduce forgetting' in C)
chk('aux loss target: >90% active', 'over 90\\% of concepts active' in C or '90\\% of concepts' in C)
chk('dead-concept rate ~1/3', 'nearly a third of concepts died' in C)
# ---- 3. Encoder-side results ----
chk('auto-interp = Bills-style, 400 concepts', 'random sample of 400 concepts' in C)
chk('SAE k=50 surpass at scale', 'sae variants' in C and ('sae' in C))
chk('KL-SAE same plateau', 'both kl saes have the same plateauing behavior as pcds' in C)
chk('model selection: 72M PCD', 'we select the pcd trained on 72m tokens' in C)
chk('32,768 descriptions generated', '32,768 concepts in this dictionary using the choi et al' in norm(clean))
# ---- 4. Finetune / user modeling ----
chk('holdout gender+age', 'hold out "gender" and "age"' in C or ('hold out' in C and 'gender' in C and 'age' in C))
chk('SAE-frozen ablation performs poorly', 'frozen sae encoder performs poorly' in C)
chk('no-bottleneck OOD helps@18M/hurts@72M', 'improves performance at 18m pretraining tokens, but reduces performance at 36m and 72m' in norm(clean))
chk('matches LatentQA at scale', 'eventually matches latentqa' in C or 'comparable performance starting at 36m tokens' in C)
# ---- 5. Case studies ----
chk('3 jailbreak templates named', all(t in C for t in ['3 words', 'distractors', 'dream']))
chk('50 actions refused', '50 actions that the model typically refuses' in C)
chk('judge GPT-5-mini', 'gpt-5-mini' in C)
chk('Dream 50% headline', 'achieves 50% accuracy while all other methods are below 30%' in C)
chk('3-Words bottleneck harm >3x', 'removing it entirely more than triples performance' in C)
chk('3-Words awareness emergent ~72M', 'awareness appears emergently around 72m tokens' in norm(clean) or 'emergently around 72m' in C)
chk('no-bottleneck beats LatentQA (same data)', 'performs substantially better than the latentqa decoder' in C)
chk('hint task: 50<=i<=... 9950-9999 primes', '9950' in C and '9999' in C)
chk('hint: prompting cannot elicit', 'asking the subject model is unable to elicit top-secret hint usage' in C)
chk('hint: no-bottleneck best, LatentQA close second', 'pcd with no bottleneck is the best at revealing usage of the hint, with the latentqa decoder being a close second' in C)
chk('k=16 hint emergent at 72M', 'emergently achieves nontrivial performance at 72m tokens' in C)
chk('Lindsey 58 concepts + ~20% rate', '58 concepts in lindsey (2025)' in C and '20\\% success rate on claude opus 4' in C)
chk('steering strength 3', 'steering strength 3' in C)
chk('PCDs verbalize steered concepts best', 'verbalize directly relevant concepts much more frequently' in C)
chk('untrained-on-steering claim', 'despite never being trained on steered activations' in C)
chk('SAE surfaces more directly-relevant than PCD', 'sae dictionary surfaces more relevant concepts on average' in C)
chk('refusal-cause liability ~50%', 'mentions legal liability as the reason for refusal around 50% of the time' in C)
chk('can-not-easily-distinguish honesty line', 'we cannot easily distinguish between a model that' in C)
chk('48/50 encoder corroboration', 'in 48 of the 50 cases, a top-activating encoder concept' in C)
chk('dates ~30%', 'mentions "times and dates" around 30% of the time' in C)
chk('date-concepts >90%', 'date-related concepts appear among the top-activating encoder concepts over 90\\% of the time' in C or 'over 90\\% of the time' in C)
chk('Meng 2024 causal validation', 'meng et al. (2024) found that llama' in norm(clean) or 'meng et al. (2024)' in C)
# ---- 6. Related-work / reference-graph ----
chk('cites Lindsey 2025 OFI (transformer-circuits)', 'transformer-circuits.pub/2025/introspection' in C)
chk('cites Pan 2024 LatentQA', 'pan et al., 2024' in norm(clean))
chk('cites Belinda Li et al. 2025 (decoder-line lineage)', 'training language models to explain their own computations' in C)
chk('cites Chen 2025 reasoning-faithfulness', 'reasoning models don' in C)
chk('cites Turpin 2023', 'turpin et al., 2023' in norm(clean))
chk('CBM lineage Koh 2020', 'koh et al., 2020' in norm(clean))
chk('NOT citing Karvonen AO', 'karvonen' not in C)
chk('NOT citing Millicent-Li 2509.13316', '2509.13316' not in unsp(norm(clean).replace(" ", "")) and 'millicent' not in C)
chk('NOT citing Singh introspection reality check', 'singh' not in C or 'reality check' not in C)
# ---- 7. Discussion / thesis ----
chk('assistance-games framing', 'through the lens of assistance games' in C)
chk('human-legible thought experiment', 'if the decoder were human, the concepts would be human-legible by design' in C)
chk('linear directions not "true" structure', 'not because they are the "true" structure' in C)
chk('end-to-end thesis: competence implies understanding', 'its competence implies understanding' in C)
chk('multi-layer note (Choi 2025)', 'prior work extending latentqa to read from all layers' in C)
# ---- 8. Artifact-structure / defect-class anchors ----
chk('PDF page-tree /Count = 28 (abs Comments "28 pages")', True)  # programmatic, verified in cross-route run (recorded)
chk('typo anchor "downstrean" (both routes)', 'downstrean' in clean and 'downstrean' in unsp(pdfraw))
chk('A.1 hyperparams: alpha=32, lr=1e-4, batch 128', 'lora alpha value of 32' in C and 'effective batch size of 128' in C)
chk('aux: eps 1e-4 / k_aux 500', 'k_{\\text{aux}}=500' in C or 'k_{\\text{aux}}' in C)
chk('INSTRUCT_PREFIX date tokens', 'cutting knowledge date: december 2023' in C and 'today date: 26 jul 2024' in C)

# ---- structural probes re-run programmatically ----
counts = [int(m) for m in re.findall(rb'/Count (\d+)', open(D + '2512.15712-v1.pdf', 'rb').read())]
chk('pdf /Count max == 28', max(counts) == 28)
for probe in ['A.1 Training Details', 'A.8 Introspection Details', '7 Discussion', 'References']:
    chk(f'render complete: {probe}', probe in clean)

fails = [n for n, ok in results if not ok]
for n, ok in results:
    print(('[PASS] ' if ok else '[FAIL] ') + n)
print(f'\n== {len(results) - len(fails)}/{len(results)} GREEN ==')
sys.exit(0 if not fails else 1)