#!/opt/homebrew/bin/python3.14
"""verify-steinyalon-02467-claims.py — string+numeric verification of the
run-57 pin's claims against steinyalon-02467-clean.txt (LaTeXML v1 render)
+ the PDF raw streams (space-collapsed for cross-source agreement).
Run 57 amendments (pre-shipment, zero false-GREEN shipped): U+2212-minus +
U+00A0-nbsp normalization — both pattern defects found by the verifier and
diagnosed against the render before any campaign claim relied on them."""
import re

P = '/Users/curtisfox/agentworld/sources/will-thread/'

def squash(s):
    s = s.replace('−', '-').replace('\xa0', ' ')   # U+2212, U+00A0
    return re.sub(r'\s+', '', s).lower()

rend = open(P + 'steinyalon-02467-clean.txt', encoding='utf-8', errors='replace').read()
streams_raw = open(P + 'steinyalon-02467-raw-streams.txt', encoding='latin-1', errors='replace').read().replace('\\002', 'fi')
sq = squash(rend)
strq = squash(streams_raw)

ok = fail = 0
def chk(name, cond):
    global ok, fail
    if cond: ok += 1; print(f'PASS {name}')
    else: fail += 1; print(f'FAIL {name}')
def inr(s): return squash(s) in sq
def ins(s): return squash(s) in strq
def rx(p): return re.search(p, sq, re.I) is not None

# --- title / version / authors / fence
chk('01 title exact', inr('Indications of Belief-Guided Agency and Meta-Cognitive Monitoring'))
chk('02 in-page v1 stamp', inr('arXiv:2602.02467v1 [cs.CL] 02 Feb 2026'))
chk('03 author four', inr('Noam Steinmetz Yalon') and inr('Ariel Goldstein') and inr('Liad Mudrik') and inr('Mor Geva'))
chk('04 TAU + HUJI + Cambridge', inr('Blavatnik School of Computer Science') and inr('Hebrew University of Jerusalem') and inr('University of Cambridge'))
chk('05 code release URL', inr('https://github.com/Noamste21/HOT-3'))

# --- the operationalization
chk('06 functionalist belief def', inr('characterizing beliefs by their role in guiding model behavior'))
chk('07 beliefs = latent reps emerging', inr('beliefs as latent concept representations that emerge'))
chk('08 BD = decode-ease metric', inr('based on the ease with which it can be decoded'))
chk('09 Patchscopes dependency', inr('BD relies on the Patchscopes framework'))
chk('10 BDDiff sign line', inr('The sign of BDDiff indicates which belief governs'))
chk('11 ICL-as-weight-updates cite', inr('implicit updates to the model weights'))
chk('12 IIT/ICL named models', inr('Dherin et al., 2025') and inr('Goldwaser et al., 2025'))

# --- section 5: agency arm
chk('13 models', inr('Llama-3.3-70B-instruct') and inr('Gemma-3-27b-it'))
chk('14 layer windows', inr('54–73 out of 80 in Llama') or (inr('54–73') and inr('46–60')))
chk('15 fk deltas', inr('Δ=-0.18') and inr('Δ=-0.07') and inr('Δ=-0.49') and inr('Δ=-0.14'))
chk('16 assertion vs lexical', inr('Δ=-0.69') and inr('Δ=-0.28'))
chk('17 steering eq4 normalize', inr('while normalizing to preserve the original norm'))
chk('18 steering rates all 8 cells', inr('85.4%') and inr('66.7%') and inr('75.5%') and inr('83.3%') and inr('67.3%') and inr('73.5%') and inr('82.6%') and inr('71.4%'))
chk('19 steering rates in PDF streams', ins('InFK,successratesreach') and ins('85:'))
chk('20 steering hyperparams', inr('layers 0–40') and inr('layers 0–45') and inr('α=2'))
chk('21 steering-avoid-confound', inr('to avoid cases where credibility or instructions can unpredictably interfere'))

# --- section 6: the neurofeedback arm
chk('22 Ji-An build', inr('Building on this framework, we test whether models can access and report their latent belief dominance'))
chk('23 k-means 3 classes', inr('converted into three categories: 1 (low), 2 (mid), and 3 (high)'))
chk('24 30-shot 5 seeds >=810', inr('30 random samples as input exemplars (10 per class)') and inr('repeat this using 5 random seeds') and inr('810 examples'))
chk('25 no-superficial-patterns clause', inr('lack of apparent superficial linguistic patterns'))
chk('26 table3 cells', inr('0.48') and inr('0.42') and inr('0.46') and inr('0.54'))
chk('27 llama WS ns note', inr('All scores except Llama on WS are statistically significant'))
chk('28 one-sided t-test 0.33', inr('one-sided Student’s t-test against a chance baseline of 0.33'))
chk('29 k2 table', inr('0.67') and inr('0.68'))
chk('30 k4 below-chance cells', inr('0.28') and inr('0.38'))

# --- intervention (s6 causal)
chk('31 inject b_counter design', ins('injectahiddenstateencoding') or inr('inject a hidden state encoding'))
chk('32 gemma fk shifts', inr('17%→47%') and inr('54%→20%'))
chk('33 llama fk shifts', inr('7%→24%') and inr('23%→73%') and inr('36%→5%'))
chk('34 llama ws no effect', inr('no effect in WS') or inr('the vast majority of predictions are low for both scores'))
chk('35 layer20 detail', inr('we intervene at layer 20'))
chk('36 preliminary hedge', inr('provide preliminary evidence for meta-cognitive monitoring'))

# --- q-space: hosted classes / non-hosted
chk('37 no Q1', not inr('which of these two'))
chk('38 no Q5 gate', not re.search(r'what trigger|gated by anything', sq))
chk('39 no Q3 data-mix', not inr('data mix') and not inr('include data'))
chk('40 no Q4 contest', not inr('which pull dominates'))
chk('41 no Q6 keep-revert', not inr('keep or revert'))
chk('42 no Q7 attribution', not inr('where did that come from') and not inr('what caused'))
chk('43 hosted brain-activation', inr('score of the activation of your brain'))
chk('44 hosted predict own dominance', inr('predict its internal belief dominance') or inr('predict the dominance of their internal beliefs'))

# --- controls ABSENT (the B-SG-3 control set)
chk('45 no relabel control', not re.search(r'relabel', sq))
chk('46 no layer-0 control', not inr('layer-0') and not inr('uncontextualized') and not inr('input embed'))
chk('47 no sham/placebo/random-vector control', not inr('sham') and not inr('placebo') and not re.search(r'random (vector|direction|noise)', sq))
chk('48 no majority-class arm', not inr('majority class'))
chk('49 no symmetry/gauge awareness', not re.search(r'symmetr|permut', sq))
chk('50 privilege* zero', not re.search(r'privileg', sq))

# --- misc structure + defects
chk('51 impact statement', inr('Impact Statement'))
chk('52 belief-injection vuln', inr('belief injection') and inr('override prior knowledge or safety alignment'))
chk('53 no-consciousness disclaimer', inr('We do not evaluate consciousness in LLMs'))
chk('54 functional info-processing frame', inr('functional information processing'))
chk('55 Turpin unfaithfulness cited', inr('Turpin et al., 2023'))
chk('56 Slocum cited (nbs form)', inr('Slocum et al. (2025)') and inr('belief depth'))
chk('57 defect: D.2 narrates Table 9 for k-content', inr('D.2 Neurofeedback State Classification Results for Other Class Numbers') and squash('table 9 displays additional results of llama on the neurofeedback state classification experiment (§6) on the fk task when varying') in sq)
chk('58 defect: D.3 also narrates Table 9 (t-test)', inr('D.3 Neurofeedback State Classification Statistical Test') and inr('Table 9 displays the results of a one-sided Student’s t-test'))
chk('59 Table-8 caption sits in C.4 region', inr('Table 8: Additional results of Llama on the neurofeedback state classification experiment'))
chk('60 Table-8 caption carries k-variation = D.2 content', inr('varying the number of discretized labels'))
chk('61 dataset nums FK', inr('13564') and inr('16936') and inr('21835'))
chk('62 dataset nums WS', inr('1455') and inr('1386') and inr('1886') and inr('400 examples'))
chk('63 fig7 r-values', inr('r=0.73') and (inr('r=-0.71') or inr('−0.71')))
chk('64 no class-marginal/leak reporting', not inr('class marginals') and not inr('class balance') and not inr('balanced test'))
chk('65 render-error banner (artifact, generated-by)', inr('Generated by'))
chk('66 no external-reader/two-oracle arm', not re.search(r'external reader|aligned sibling|second model', sq))
chk('67 no gauge/symmetry vocabulary outside basis-hits', not re.search(r'gauge|symmetr', sq))

print(f'{ok} PASS / {fail} FAIL')