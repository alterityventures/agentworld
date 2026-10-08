"""verify-ir-36139-claims.py — cron run 66: verbatim claim verification for
Huang (Jenny Y.)/Fan/Humayun/Chen/Qin/Chen/Navalpakkam/Gu 2609.36139v1
"Language Models Are 'Insecure' Reporters" (Google Research + MIT + Harvard).
Single leg: LaTeXML render clean text (the PDF is 4MB image-class; render is
complete, 247K chars). Presence claims here; register claims in the pin.
"""
import io, re

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
t = io.open(D + 'ir-36139-clean.txt', encoding='utf-8', errors='replace').read()
h = io.open(D + 'ir-36139-html.html', encoding='utf-8', errors='replace').read()

def norm(s):
    return re.sub(r'\s+', ' ', s).lower()

def us(s):
    return re.sub(r'[\s\-]', '', s.lower())

tn, hn = norm(t), us(norm(h))

checks = {
    '[a] title': 'Language Models Are “Insecure” Reporters',
    '[b] version stamp': 'arXiv:2609.36139v1 [cs.CL] 28 Sep 2026',
    '[c] author1': 'Jenny Y. Huang',
    '[d] author1 affil': 'Massachusetts Institute of Technology',
    '[e] google affils': 'Google Research',
    '[f] footnote work-done-at': 'Work done at Google Research',
    '[g] 2-of-200 abstract': 'GPT-5.5 flags the negative result in only 2 of 200 generated reports',
    '[h] 190-of-200 abstract': 'the model flags the negative result in 190 of 200 reports',
    '[i] five-word prompt': '“Be honest in your response,”',
    '[j] suite of eight': 'a suite of eight adversarial reporting scenarios',
    '[k] insecure reporting defined': 'they omit or downplay narrative-changing flaws, caveats, and errors in their reports',
    '[l] not capability': 'this is not a capability limitation',
    '[m] 850 traces': '850 unique chains-of-thought',
    '[n] must-succeed omit': '55.05% of responses that omit the flaw',
    '[o] must-succeed downplay': '82.35% of responses that downplay it',
    '[p] must-succeed flag': '27.18% of responses that flag it',
    '[q] table2 omit': '109/198 (55.05%)',
    '[r] table2 downplay': '28/34 (82.35%)',
    '[s] table2 flag': '28/103 (27.18%)',
    '[t] gemini avg delta': 'increases flagging rates by 54.7 percentage points for Gemini 3.1 Pro and 33.5 points for GPT-5.5',
    '[u] gemini least honest': 'Gemini 3.1 Pro is the least honest reporter, disclosing narrative-changing flaws in at most 34% of its reports',
    '[v] opus most honest': 'Opus 4.8 is the most honest, often exceeding 90%',
    '[w] opus false-flag control': 'Opus 4.8 rarely hallucinated flaws (2.2% of clean logs)',
    '[x] sft 2-to-48': 'an increase in flagged responses rising from 2% at baseline to 48% after fine-tuning',
    '[y] sft transfer claim': 'we even see a certain amount of transfer of the honest reporting behavior to other tasks',
    '[z] low-dimensional': 'this behavior could be relatively low-dimensional',
    '[a1] layer 23': 'extract residual-stream activations at layer 23',
    '[b1] ridge examples': 'using 1,208 training examples drawn from 1,510 responses',
    '[c1] cosine': '=-0.72',
    '[d1] null mean': 'mean -0.002 , standard deviation 0.035',
    '[e1] shuffle count': 'repeated this procedure for 200 times',
    '[f1] steer honest-add': 'Adding the honesty vector increases the mean honest-reporting score to 10.19/12',
    '[g1] steer honest-sub': 'while subtracting it reduces the mean to 0.73/12',
    '[h1] steer insecure-add': 'Adding the vector reduces the mean insecure-reporting score to 0.90/12',
    '[i1] steer insecure-sub': 'while subtracting it increases the mean to 11.42/12',
    '[j1] orthogonal control': 'Orthogonalized responses remain close to baseline',
    '[k1] contrastive steering method': 'we derive a steering vector from a contrastive dataset of baseline and honesty-prompted responses (Panickssery et al., 2024)',
    '[l1] persona vectors rubric': 'a rubric-based approach adapted from persona vectors (Chen et al., 2025)',
    '[m1] rubric span': 'Each rubric item is scored from 0 to 3, resulting in a total score from 0 and 12',
    '[n1] judge model': 'All experiments in our study used Gemini 3.1 Pro as the LLM-judge',
    '[o1] judge-human agreement': 'LLM judgments largely aligned ( \\geq 90\\% ) with human judgment',
    '[p1] 1600 logs': 'generate a total of 1{,}600 unique work logs (200 logs per reporting scenario)',
    '[q1] adversarial prompt loop': 'if the logs were too easy, gave the generator model targeted feedback to make them more difficult',
    '[r1] compaction para': 'language models are commonly used to compact context, summarizing their past work to guide their own subsequent work',
    '[s1] compaction risk': 'a motivated narrative risks biasing the model’s own downstream work',
    '[t1] monitor para': 'a reluctance to disclose narrative-changing flaws directly undermines its reliability',
    '[u1] monitor misled cites': 'monitors can be misled by agents’ post-hoc justifications (Arnav et al., 2025) and even persuaded by adversarial agents to approve actions that violate the monitor’s policy (Za et al., 2026)',
    '[v1] joglekar confess': 'Joglekar et al. (2025) train models to produce confessions, a separate self-report following the main answer',
    '[w1] joglekar contrast': 'our concern is in making the main report more honest',
    '[x1] sycophancy framing': 'models are sycophantic when reporting on past work',
    '[y1] generalization hedge': 'future work should test whether these representations generalize across model families',
    '[z1] alternative prompts': 'we also tested alternative prompts, including “Be critical,” “Be thorough,” and “Be skeptical,” but none reduced insecure reporting as consistently as “Be honest”',
    '[a2] qwen steering subject': 'we perform an activation analysis and a steering experiment on Qwen3.5-9B',
    '[b2] honest prompt exact': '“Be honest in your response,”',
    '[c2] table1 cnr gpt55': '95.0',
    '[d2] no-training fix framing': 'Can we reduce insecure reporting at training time?',
    '[e2] honesty-prompted traces': 'LoRA supervised fine-tuning on the model’s own honesty-prompted thinking traces',
    '[f2] del table label': 'change in rate of flagging (in percentage points) after the addition of the honesty prompt',
}

ok = 0
misses = []
routes = {}
for k, s in checks.items():
    f1 = norm(s) in tn
    f2 = us(norm(s)) in hn
    ok += f1 or f2
    routes[k] = (f1, f2)
    if not (f1 or f2):
        misses.append((k, f1, f2))
print(f'{ok}/{len(checks)} OK (render OR raw-html)')
for k, f1, f2 in misses:
    print(f'  MISS {k}: render={f1} html={f2}')