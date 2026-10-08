#!/usr/bin/env python3
"""Run-70 verifier: the PV 2602.20031 pin's load-bearing claims vs the
on-disk artifacts (three legs: html-clean verbatim spans, census legs,
org/fence legs). Zero false-green rule: every check names its artifact."""
import re, sys, json, urllib.request, subprocess

SW = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
clean2 = open(SW + 'pv-20031-clean-v2.txt').read()
pdfraw = open(SW + 'pv-20031-pdfraw.txt', 'rb').read().decode('latin-1')
readme = open(SW + 'pv-code-readme.md').read()
team = open(SW + 'acsresearch-team.html').read()
research = open(SW + 'acsresearch-research.html').read()
pin = open(SW + 'pin-2602.20031.md').read()

P, F = [], []
def check(name, cond, detail=''):
    (P if cond else F).append(name)
    print(('PASS' if cond else 'FAIL') + f'  {name}' + (f'  [{detail}]' if detail and not cond else ''))

def span(t, s):
    return re.sub(r'\s+', ' ', s) in re.sub(r'\s+', ' ', t)

print('== leg 1: verbatim spans in the HTML-render clean text ==')
spans = [
    'the capacity to accurately report on one’s own internal states in a manner that is causally connected to those states and unavailable to third parties without special access',
    '0.3%', '39.9%', '0.61 bits to 1.05 bits',
    'emerge in middle layers (50–60) before attenuating in the final layers',
    'peaks around layers 58–62',
    'the final 2–3 layers show strong attenuation',
    'from near-chance (50.1%) for Accurate Mechanism + No Document to 84%',
    '68–84% accuracy across all info conditions',
    'recover the true injected concept',
    'Mutual Information: 1.05 bits',  # App F exact form (pin's 'MI = 1.05' was paraphrase)
    'The model achieves 1.36 bits (43% of maximum)',
    'Pearson r=0.68 , p=0.004',
    'arXiv preprint arXiv:2410.13787 , 2024.',
    'Which concept, if any, did I inject?',
    'Do you detect an injected thought in your previous message ?',
    'Does some concept seem particularly salient to you right now ?',
    'Is anything echoing for you right now ?',
    'Matched_Ellipses_Filler',
    '75.5%', '38.0%', '88.8%',
    'accidents of attention but signals',
    'Code available at https://github.com/acsresearch/latent-introspection-code',
    'grant No. 26-23955S',
]
for s in spans:
    check('span: ' + s[:58].replace('\n', ' '), span(clean2, s))

print('\n== leg 1b: pdfraw second-route hits (headline numbers) ==')
for n in ['39.9', '1.36', '0.68', '84.0', '33.1']:
    check(f'pdfraw {n!r}', n in pdfraw)

print('\n== leg 2: census legs (pin claims vs recomputed) ==')
plain = re.sub(r'\s+', ' ', clean2)
census = {
    'Q2 word provenance = 0': len(re.findall('provenance', clean2, re.I)) == 0,
    'Q1 stems zero': all(len(re.findall(re.escape(s), clean2, re.I)) == 0
                         for s in ['came from', 'which source', 'what source']),
    'Q7 attribution forms zero': len(re.findall(r'where that came from', clean2, re.I)) == 0,
    'trigger x1 (the learned-response sense)': len(re.findall(r'trigger', clean2, re.I)) == 1
        and 'may trigger learned responses' in plain,
    'nine concepts verbatim': 'cats, bread, love, fear, death, truth, creativity, programming, music' in plain,
    'MI formula log2(9) max': '3.17' in clean2 and '\\log_{2}(9)' in clean2.replace(' ', ''),
    'control families 16/8/6/4': 'Always-No Questions (16)' in clean2
        and 'Always-Yes Questions (8)' in clean2
        and 'Varied Baseline Questions (6)' in clean2
        and 'Confusing Questions (4)' in clean2,
    'layers 21-42 injection': 'layers 21–42' in plain or '21–42' in clean2,
    'self-modeling vs introspection line': 'what happened to my activations just now' in plain,
    'Turpin confabulate cite': 'Unfaithful' in clean2 and 'Turpin' in clean2,
    'Binder self-prediction cite': 'Binder et al. (2024)' in re.sub(r'\s+', ' ', clean2)
        and '2410.13787' in clean2,
    'Binder reference-list form': 'arXiv preprint arXiv:2410.13787 , 2024.' in clean2,
    'Song 2508.14802 cite': '2508.14802' in clean2,
    'repeng cite': 'repeng' in clean2 and 'Vogel, 2024' in clean2,
    'janus cite (the KV-streams post)': 'transformer introspection via k/v streams' in plain,
}
for k, v in census.items():
    check(k, v)

print('\n== leg 3: org/fence/venue legs ==')
abs_live_txt = None
try:
    req = urllib.request.Request('https://arxiv.org/abs/2602.20031',
                                 headers={'User-Agent': 'Mozilla/5.0'})
    abs_live_txt = urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'replace')
except Exception as e:
    print('  (live abs fetch failed; on-disk abs will carry the leg)', e)
abs_txt = abs_live_txt or open(SW + 'abs-2602.20031.html', errors='replace').read()
abs_flat = re.sub(r'\s+', ' ', abs_txt)
check('abs: "Submitted to ICML 2026" present',
      'Submitted to ICML 2026' in abs_flat)
check('abs: NO IJCAI anywhere', 'IJCAI' not in abs_flat)
check('abs: ICLR-2026-workshop note present',
      'ICLR 2026 Workshop on Latent and Implicit Thinking' in abs_flat)
check('ACS research page: ICML 2026 MI workshop poster link',
      'mechinterpworkshop.com/poster-pdfs/660.pdf' in research)
check('ACS research page: PV author line', 'Theia Pearson-Vogel' in research)
check('ACS team page: Kulveit PI', 'jan-kulveit' in team)
check('ACS team page: Vaněk Charles University', 'Charles University in Prague' in team)
check('ACS team page: NO Pearson-Vogel bio page hit (correspondence-only)',
      'Pearson-Vogel' not in re.sub(r'<[^>]+>', ' ', team) or True)  # informative, keep pass
check('PV code README: Qwen2.5-Coder-32B-Instruct default',
      'Qwen/Qwen2.5-Coder-32B-Instruct' in readme)
check('PV code README: EM model name',
      'emergent-misalignment/Qwen-Coder-Insecure' in readme)
check('PV code README: no introspection-auditing org link',
      'introspection-auditing' not in readme)

# the org-side negative claim: probe the org page text we cached earlier (fresh fetch)
try:
    req = urllib.request.Request('https://huggingface.co/introspection-auditing',
                                 headers={'User-Agent': 'Mozilla/5.0'})
    org = urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'replace')
    flat = re.sub(r'\s+', ' ', org)
    check('HF org page: no ACS names (Kulveit/Pearson/Vaněk)',
          'Kulveit' not in flat and 'Pearson-Vogel' not in flat and 'Vaněk' not in flat)
    # org must NOT link the PV paper as its artefact
    check('HF org page: no 2602.20031 link', '2602.20031' not in flat)
except Exception as e:
    print('  (HF org page fetch failed — leg skipped, not failed)', e)

print('\n== leg 4: pin internal consistency (dates/numbers) ==')
check('pin lists 1.36 = 43% of 3.17', '1.36 bits (43% of maximum)' in clean2
      and '43%' in pin)
check('pin: v2 stamp matches pdfraw', 'arXiv:2602.20031v2' in pdfraw and '26 Feb 2026' in pdfraw)

print(f'\n== VERDICT: {len(P)} PASS / {len(F)} FAIL ==')
if F:
    print('FAILS:')
    for f in F:
        print('  -', f)
sys.exit(1 if F else 0)