"""Full claim-verification pass for the run's [UV] pair (Lubana 2511.01836v3 + Bigelow 2511.00617v2).

Every claim the NOTES entry will make is checked against the on-disk clean
text (extracted from the arXiv HTML render whose margin stamp matches the
pinned abs-page version). Output: PASS/FAIL table printed to stdout AND
written to verify-uvpair2-output.txt for the pin-file provenance links.
"""
import re
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

def load(fid):
    with open(os.path.join(HERE, f"{fid}-clean.txt"), encoding="utf-8") as fh:
        return fh.read()

lub = load("2511.01836")
big = load("2511.00617")

def norm(s):
    # collapse whitespace to single spaces for robust matching
    return re.sub(r"\s+", " ", s)

lub_n = norm(lub)
big_n = norm(big)

CHECKS = []

def check(desc, text, pat, flags=0):
    m = re.search(pat, text, flags)
    CHECKS.append((desc, bool(m), (m.group(0)[:220] if m else "")))

# ---------- LUBANA 2511.01836v3 ----------
check("L1 stamp arXiv:2511.01836v3", lub, r"arXiv:2511\.01836v3 \[cs\.LG\] 24 Nov 2025")
check("L2 title exact", lub, r"Priors in Time: Missing Inductive Biases for Language Model Interpretability")
check("L3 SAE independence prior across time", lub,
      r"priors that assume independence of concepts (?:across|over|through) time")
check("L4 stationarity implication", lub, r"implying stationarity")
check("L5 TFA two-part decomposition", lub,
      r"predictable component.{0,120}residual component.{0,120}novel information|novel information.{0,200}predictable component.{0,200}residual")
check("L6 temporal inductive bias objective name", lub, r"Temporal Feature Analy[sz]ers?")
check("L7 garden path parsing", lub, r"garden[ -]path")
check("L8 event boundaries", lub, r"event boundaries")
check("L9 SAE pitfalls statement", lub, r"existing SAEs show significant pitfalls")
check("L10 conceptual dimensionality growth", lub, r"growth in conceptual dimensionality")
check("L11 context-dependent correlations", lub, r"context[- ]dependent correlations")
check("L12 non-stationarity", lub, r"non[- ]stationarity")
check("L13 neuroscience inspiration", lub, r"computational neuroscience")
check("L14 slow vs fast information", lub, r"slow[- ]moving information", re.I)
# finer structure claims (search in the body; tolerant)
check("L15 predictable/residual split operationalization", lub,
      r"[Pp]redictable.{0,60}[Rr]esidual")
check("L16 predictive-checking/forecasting language", lub,
      r"predictab\w+|forecast|anticipat\w+", re.I)

# ---------- BIGELOW 2511.00617v2 ----------
check("B1 stamp arXiv:2511.00617v2", big, r"arXiv:2511\.00617v2 \[cs\.LG\] 12 Mar 2026")
check("B2 title exact", big,
      r"Belief Dynamics Reveal the Dual Nature of In-Context Learning and Activation Steering")
check("B3 steering = change concept priors", big, r"steering operates by changing concept priors")
check("B4 ICL = accumulation of evidence", big, r"in-context learning leads to an accumulation of evidence")
check("B5 closed-form Bayesian model", big, r"closed-form Bayesian model")
check("B6 sigmoidal learning curves", big, r"sigmoidal learning curves")
check("B7 additivity in log-belief space", big, r"additivity of both interventions in log-belief space")
check("B8 distinct phases / sudden shifts", big, r"distinct phases such that sudden and dramatic behavioral shifts")
check("B9 many-shot ICL inspiration", big, r"many-shot in-context learning")
check("B10 dual nature framing", big, r"[Dd]ual [Nn]ature")
check("B11 Bayesian perspective", big, r"Bayesian perspective")

passed = sum(1 for _, ok, _ in CHECKS if ok)
print(f"\n===== {passed}/{len(CHECKS)} PASS =====")
for desc, ok, snippet in CHECKS:
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {desc}" + ("" if ok else "  << NOT FOUND"))

with open(os.path.join(HERE, "verify-uvpair2-output.txt"), "w") as fh:
    fh.write(f"verify-uvpair2 claims: {passed}/{len(CHECKS)} PASS\n")
    for desc, ok, snippet in CHECKS:
        fh.write(f"[{'PASS' if ok else 'FAIL'}] {desc}\n      {snippet}\n")

sys.exit(0 if passed == len(CHECKS) else 1)