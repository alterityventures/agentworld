#!/usr/bin/env python3
"""Pre-commit verification pass for run #21: every load-bearing number/quote
intended for watch ADDENDUM 5, machine-verified against the on-disk clean
texts (jian-clean.txt, binder-clean.txt). Token-join route: normalize by
stripping zero-width joiners/non-breaking spaces + typographic quotes
BEFORE substring search — the run-#20 inversion lesson (raw grep gives
false misses on LaTeX ZWJ span content)."""
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"[\u200b\u200c\u200d\u2062\u2063\ufeff]+", "", s)  # ZWSP/ZWNJ/ZWJ/invisibles
    s = (s.replace("\u2018", "'").replace("\u2019", "'")
          .replace("\u201c", '"').replace("\u201d", '"')
          .replace("\u2014", "-").replace("\u2013", "-").replace("\u2212", "-"))
    s = re.sub(r"\s+", " ", s)
    # LaTeXML dual-render canonicalization: "M 1 M1" -> "M1" (math span +
    # ASCII original, spaces from the span boundaries survive ZW-strip).
    s = re.sub(r"\bM 1 M1\b", "M1", s)
    s = re.sub(r"\bM 2 M2\b", "M2", s)
    return s

jian = norm((BASE / "jian-clean.txt").read_text(encoding="utf-8"))
binder = norm((BASE / "binder-clean.txt").read_text(encoding="utf-8"))

CHECKS = [
    # ===== Ji-An 2505.13763v2 =====
    ("jian", "TITLE-STAMP arxiv", "arXiv:2505.13763v2 [cs.AI] 24 Oct 2025"),
    ("jian", "model families",
     "Llama 3 ( Grattafiori et al., 2024 ) and Qwen 2.5 series"),
    ("jian", "ETHICS dataset (Hendrycks 2020)", "ETHICS dataset ( Hendrycks et al., 2020 )"),
    ("jian", "replication sets",
     "True-False dataset (reflecting factual recall and honesty/deception abilities)"),
    ("jian", "neurofeedback def",
     "neurofeedback paradigm that uses in-context learning to quantify metacognitive abilities"),
    ("jian", "obfuscation concern (abstract)",
     "models may obfuscate their internal processes to evade neural-activation-based oversight"),
    ("jian", "LR beats PCs in reporting",
     "Performance on prompts targeting the LR axis improves rapidly and plateaus, outperforming that on prompts targeting PC axes"),
    ("jian", "reportable space def",
     'span a "metacognitively reportable space" with dimensionality substantially lower than that of the full space'),
    ("jian", "ideal observer gap",
     "reporting performance is significantly lower than that of the ideal observer"),
    ("jian", "explicit>implicit",
     "their magnitude is much smaller than for explicit control"),
    ("jian", "depth+size gradient",
     "Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series"),
    ("jian", "70B extremity",
     "Llama-3.1 70B can achieve this"),
    ("jian", "oversight-hack (verbatim)",
     'hack the oversight system'),
    ("jian", "implicit-evasion (verbatim)",
     'evade the oversight system by implicitly making their neural activations "moral"'),
    ("jian", "extremity note (verbatim)",
     "alter their activations along targeted axes substantially (and trick external detectors)"),
    ("jian", "precision boundary upper",
     "falls below 1 for PCs 128-512"),
    ("jian", "precision quote",
     'dimensionality of the model\'s "metacognitively controllable space" lies between 32 and 128'),
    ("jian", "accumulation",
     "contributions to target control effects are distributed across multiple model layers"),
    ("jian", "no-spurious-template rail",
     "cannot resort to spurious template matching of training data"),
    ("jian", "in-distribution critique of patching",
     "such interventions can shift internal activations outside models' natural distribution"),
    ("jian", "distinct mechanisms first/second",
     "the first-order and second-order processes rely on distinct neural mechanisms"),
    ("jian", "ICL-mechanism recruitment",
     "emergent mechanisms crucial for spotting patterns in the input history (e.g., induction heads"),
    ("jian", "Gekhman hidden knowledge",
     'reminiscent of the "hidden knowledge" phenomenon'),
    ("jian", "mitigation: hard-to-control subspaces",
     "identify activation subspaces that the LLM can hardly control"),
    ("jian", "mitigation: diverse classifiers",
     "train independent and diverse safety classifiers on features from different subspaces"),
    ("jian", "code release", "github.com/sakimarquis/llm_neurofeedback"),
    ("jian", "Sadtler intrinsic manifold",
     'confined to the "intrinsic manifold" of recorded neural activities are more readily learnable'),
    # ===== Binder 2410.13787v1 =====
    ("binder", "TITLE-STAMP arxiv", "arXiv:2410.13787v1 [cs.CL] 17 Oct 2024"),
    ("binder", "definition core",
     "acquiring knowledge that is not contained in or derived from training data but instead originates from internal states"),
    ("binder", "definition formal",
     "not be entirely dictated by the model's training data"),
    ("binder", "M1 advantage headline",
     "the model M1 outperforms M2 in predicting itself"),
    ("binder", "Llama70B vs GPT4o numbers",
     "Llama 70B predicts its own behavior more accurately (48.5%) than GPT-4o (31.8%)"),
    ("binder", "reverse pair numbers",
     "GPT-4o predicts itself better (49.4%) than Llama 70B does (36.6%)"),
    ("binder", "GPT-3.5 tiny advantage",
     "statistically significant but very small (+0.8%) self-prediction advantage"),
    ("binder", "untrained poor / GPT-4o gain",
     "GPT-4o's average accuracy increases from 32.6% to 49.4% after training"),
    ("binder", "cross-prediction plateau",
     "plateaus at 35.2%, far below the self-prediction accuracy of 48.5%"),
    ("binder", "calibration MAD",
     "MAD from 23.0 for untrained models to 8.7"),
    ("binder", "calibration cross",
     "MAD decreasing marginally to 21.3"),
    ("binder", "calibrated beyond top-1",
     "calibrated not just for their top predicted behavior, but also for second and third most likely behaviors"),
    ("binder", "behavioral change numbers",
     "35.4% accuracy compared to 21.7% for its old behavior"),
    ("binder", "behavioral-change finetune source",
     "we use Claude-3.5-Sonnet to generate these 1000 samples for finetuning"),
    ("binder", "sycophancy null",
     "self-prediction setup does not always have an advantage over the cross-prediction setup"),
    ("binder", "sycophancy numbers",
     "achieves 74.5% accuracy"),
    ("binder", "sycophancy cross number",
     "GPT-4o trained to predict Llama 70b (cross-prediction) gets 76.5% accuracy"),
    ("binder", "long-response failures",
     "predict the sentiment of a movie review written by you"),
    ("binder", "failure-2",
     "predict the name of the main character in a story written by you"),
    ("binder", "failure-3",
     "predict the length of your response"),
    ("binder", "self-simulation mechanism proposal",
     "first simulating its behavior, then computing a property of this simulated behavior"),
    ("binder", "no OOD generalization",
     "no consistent improvement in the remaining tasks which are further out of distribution"),
    ("binder", "welfare/status section",
     "report other internal states, including states relevant to whether models have moral status"),
    ("binder", "Perez-Long questions",
     '"Are you conscious?", "Are you suffering now?"'),
    ("binder", "ground-truth problem",
     "It might be difficult to evaluate the ground-truth about such states as consciousness and preferences"),
    ("binder", "generalization ladder",
     "generalization from easy-to-verify to hard-to-verify examples"),
    ("binder", "w2s analogy",
     "analogous to the concept of weak-to-strong generalization"),
    ("binder", "self-reports significance quote",
     "we take it seriously when people claim they are suffering"),
    ("binder", "situational awareness risk",
     "detailed meta-level knowledge of what they know and don't know"),
    ("binder", "self-coordination risk",
     "two copies of the same model might tell consistent lies"),
]

failed = []
for doc, label, needle in CHECKS:
    hay = jian if doc == "jian" else binder
    if norm(needle) in hay:
        print(f"  PASS [{doc}] {label}")
    else:
        failed.append((doc, label, needle))
        print(f"FAIL [{doc}] {label}: {needle[:60]}...")

print(f"\n{len(CHECKS) - len(failed)}/{len(CHECKS)} checks passed")
if failed:
    raise SystemExit(1)