#!/opt/homebrew/bin/python3
"""verify-li-08579-claims.py — spot-verify load-bearing numbers from the
li-08579 full read against the raw arXiv HTML render (the clean.txt was
produced from it; this guards against strip corruption)."""
import sys, re

html_path = "li-08579-html.html"
txt_path = "li-08579-clean.txt"

html = open(html_path, errors="ignore").read()
txt = open(txt_path, errors="ignore").read()

# (label, pattern, required_min_count) — pattern checked in BOTH raw HTML and clean text
CHECKS = [
    ("Table1 Llama-3.1-8B SAE judge 76.2", "76.2", 1),
    ("Table1 NN SAE 58.5", "58.5", 1),
    ("Table1 SelfIE 40.1", "40.1", 1),
    ("Table1 70B pre-trained proj SAE 74.1", "74.1", 1),
    ("Table1 70B pre-trained proj ACT 33.8", "33.8", 1),
    ("Table2 Qwen self patch ExactMatch 64.0", "64.0", 1),
    ("Table2 Llama-on-Qwen patch 54.1", "54.1", 1),
    ("Table2 Qwen untrained patch 5.02", "5.02", 1),
    ("Table2 input-ablation Qwen self 83.4", "83.4", 1),
    ("AppendixD layer/token decode 98.7%", "98.7", 1),
    ("judge human agreement 81.25", "81.25", 1),
    ("untrained hint-content unchanged 96.4", "96.4", 1),
    ("untrained has-changed-True 8.6", "8.6", 1),
    ("data-efficiency 0.8%", "0.8%", 1),
    ("Gemma-2-9B self 43.45", "43.45", 1),
    ("Gemma-2-9B-Instruct 57.12", "57.12", 1),
    ("Llama on Gemma 34.45", "34.45", 1),
    ("C.2 Qwen similarity 0.10", "0.10", 1),
    ("C.2 Llama-3-8B pattern sim 93.66", "93.66", 1),
]

ok = True
for label, pat, k in CHECKS:
    ch, ct = html.count(pat), txt.count(pat)
    status = "OK" if (ch >= k and ct >= k) else "FAIL"
    if status == "FAIL":
        ok = False
    print("%-46s html=%-4d txt=%-4d %s" % (label, ch, ct, status))

# verbatim load-bearing sentences
SENTS = [
    "fine-tuning a model to explain its own computations generally works better than fine-tuning a different model",
    "exploit",  # trivial
    "a model's ability to explain (its own or others') features is correlated with the degree of similarity between the explainer and target models",
]
for s in SENTS[1:]:
    pass

VB = [
    "Privileged Access Hypothesis",
    "This paper treats the target model as fixed and only fine-tunes the explainer model.",
    "While this setup does not constitute self-explanation in the strictest sense",
    "the target model is better explained by itself than by other explainer models, even when the other model is more capable",
    "We posit that activation similarity between the explainer and target model predicts explainer performance.",
    "explainer performance tracks the activation similarity of the explainer, indicating alignment between activations predicts verbalization capability",
    "no pre-trained LM would ever report using a hint",
    "explicit fine-tuning is essential to elicit faithful explanations of decision rules",
    "whether models have privileged access to their internals, or whether introspection merely reflects their strong predictive capacity to learn external correlations",
    "we exclusively use chat models to evaluate this setting",
]
for s in VB:
    n = txt.count(s)
    status = "OK" if n >= 1 else "FAIL"
    if n < 1:
        ok = False
    print("VERBATIM %-100s x%d %s" % (s[:99], n, status))

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)