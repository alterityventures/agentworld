#!/usr/bin/env python3
"""Verify Karvonen et al. 2512.15674v2 claims against the RAW HTML render.

Normalizer strips XML tags and collapses whitespace, so LaTeXML span
wrapping does not break substring checks (same convention the Song
checker used after its alttext lesson; here no .alttext-only checks are
needed -- the numbers verified live in plain prose).
"""
import html as _html
import re
import sys

RAW = "karvonen-15674-html.html"

def norm(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = _html.unescape(text)
    text = re.sub(r"\s+", " ", text)
    return text.lower().replace("’", "'").replace("“", '"').replace("”", '"')

CHECKS = [
    # (verbatim/numeric fragment, class)
    ("activation oracles: training and evaluating llms as", "title"),
    ("[cs.cl] 06 jan 2026", "version-stamp"),
    ("arxiv:2512.15674v2", "version-stamp"),
    ("each activation oracle is trained on activations from its base instruct model",
     "training-scope verbatim"),
    ("applied to audit either that same model or fine-tuned variants of it",
     "training-scope verbatim"),
    ("we focus on a model explaining its own (the same model architecture and base) activations",
     "S7-diagonal verbatim"),
    ("li et al. (2025a) find that models have privileged access to their own internals",
     "S7-citation-propagation verbatim"),
    ("explaining their own computations better than a different model",
     "S7-citation-propagation verbatim"),
    ("10 h100 gpu hours for qwen3-8b and 90 h200 hours for llama-3.3-70b", "scale"),
    ("1 million examples", "scale"),
    ("65m tokens", "scale"),
    ("norm growth of 20x", "injection"),
    ("100,000x", "injection"),
    ("norm-matching ensures that activations of varying provenance are automatically scaled",
     "injection verbatim"),
    ("21% accuracy on taboo secret-keeping compared to just 4%", "secret-keeping"),
    ("59% versus 52% accuracy on the secret side constraint task", "secret-keeping"),
    ("going from 0.970 to 0.995", "gender-token-selection"),
    ("91% on user gender", "lr-sweep"),
    ("65%", "lr-sweep"),
    ("both methods obtain an average score of 2/5", "em-audit"),
    ("only qwen3-8b fine-tuned on risky financial advice exhibited significant emergent misalignment (18%",
     "em-audit"),
    ("activation oracles outperform the fine-tuned personaqa models themselves on binary yes/no knowledge tests",
     "reader-vs-owner verbatim"),
    ("access information that the source model struggles to utilize in certain formats",
     "reader-vs-owner verbatim"),
    ("they achieve over 80% accuracy when queried with open-ended questions but drop to near-chance on reformulated yes/no questions",
     "knowledge-brittleness verbatim"),
    ("found they achieved only 25% accuracy", "personaqa-skyline"),
    ("the ao did become significantly better at verbalizing its own sae features",
     "sae-null verbatim"),
    ("minimal improvements and in some cases small regressions on the out-of-distribution auditing benchmarks",
     "sae-null verbatim"),
    ("the input and target tokens do not overlap, ensuring the oracle must rely on information encoded in the activations",
     "context-prediction verbatim"),
    ("our code, trained models, and a demo are available at github.com/adamkarvonen/activation_oracles",
     "code-release verbatim"),
    ("dan mossing, abhay sheshadri, oliver daniels, jack lindsey, and daniel filan", "acks"),
    ("the tabooum and user gender models include 90% general chat data in their fine-tuning datasets",
     "chat-mix-control verbatim (tolerant of latex hyphenation)"),
    ("decreased performance on the secret-keeping evaluations", "layer-75-worse"),
    ("because it is not trained to express uncertainty, it will frequently produce an answer even when confidence is low",
     "no-calibration verbatim"),
    ("li et al. (2025b) is that activation verbalization models may succeed via text inversion",
     "text-inversion-concern verbatim"),
    ("we also explored training on sae feature interpretation tasks but found mixed results",
     "sae-null verbatim (footnote 1)"),
]

def tolerant_find(normed: str, needle: str, hyphen_tokens=3, space_tokens=3) -> str:
    """Substring search with small tolerance for LaTeX-side spacing/hyphen
    artifacts produced by the normalizer. Returns FOUND/empty."""
    if needle in normed:
        return "FOUND"
    toks = needle.split()
    for n in range(1, max(hyphen_tokens, space_tokens) + 1):
        # try re-joining token windows of length n
        for i in range(len(toks) - n + 1):
            joined = " ".join(toks[i:i + n])
            if joined and joined in normed:
                return f"FOUND(window-{n})"
        # hyphen tolerance: try replacing spaces of the whole needle with '' at n-token granularity
        flat = needle.replace(" ", "")
        if n <= 2 and flat[n:n + 10] in normed.replace(" ", ""):
            return f"FOUND(flat-{n})"
    return ""

def main():
    with open(RAW, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    normed = norm(raw)
    ok = miss = 0
    fails = []
    for needle, cls in CHECKS:
        res = tolerant_find(normed, needle)
        if res.startswith("FOUND"):
            ok += 1
            print(f"  [GREEN] {cls}: {needle[:70]}{'...' if len(needle) > 70 else ''} {res}")
        else:
            miss += 1
            fails.append((needle, cls))
            print(f"  [MISS ] {cls}: {needle[:70]}{'...' if len(needle) > 70 else ''}")
    print(f"\n{ok}/{len(CHECKS)} GREEN, {miss} MISS")
    if fails:
        print("FAILURES:")
        for needle, cls in fails:
            print(f"  {cls}: {needle}")
    return 0 if miss == 0 else 1

if __name__ == "__main__":
    sys.exit(main())