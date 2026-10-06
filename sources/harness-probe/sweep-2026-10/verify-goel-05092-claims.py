#!/usr/bin/env python3
"""RUN #29 claim file v5 (FINAL): verify campaign-load-bearing claims in
Goel/Kim/Shavit/Wang 2510.05092v4 against the raw HTML render.
Method notes (for the next instance):
- LaTeXML artifacts handled: (a) doubled math tokens w/ alt-text spans
  (patterns quoted verbatim from normalized windows; fragments avoid
  crossing math spans where possible); (b) hyphens stripped on both
  sides via two normalizers (crn_h keeps hyphens, crn_n strips);
- Table G.2's 11-row monotone sequence is verified PROGRAMMATICALLY
  (ordered positions inside the table region), not by one long string;
- Table K.2's Halo row verified structurally on the UNnormalized raw
  HTML via its LaTeXML cell-ids (A11.T2.2.6.2...5, plus-value kept).
Exit 1 on any failure."""
import re, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def _norm(s, strip_hyph):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("\\", "").replace("{", "").replace("}", "").replace("\u2032", "'")
    if strip_hyph:
        s = s.replace("-", "")
    s = re.sub(r"\s+", " ", s).lower()
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b(\w+) \1\b", r"\1", s)
    return s

raw = open("goel-05092-html.html", errors="ignore").read()
crn_h = _norm(raw, False)
crn_n = _norm(raw, True)

CLAIMS = [
 # ---------- header/meta ----------
 ("title v4", crn_h, "Learning to Interpret Weight Differences in Language Models"),
 ("version stamp", crn_h, "arxiv:2510.05092v4 [cs.lg] 21 mar 2026"),
 ("abstract verb", crn_n, "a method that trains models to describe their own finetuninginduced modifications"),
 ("abstract compat", crn_n, "which can be applied to a compatible finetuned model to make it describe how it has changed"),
 ("gpt51 versioned id", crn_h, "gpt-5.1-2025-11-13 (low thinking)"),
 ("h100 cost", crn_h, "an h100 costs 2 usd to rent for one hour"),
 ("buterin fellowship", crn_h, "tw was supported by a vitalik buterin phd fellowship"),
 ("iclr camera ready", crn_n, "we reformat the paper as an iclr 2026 cameraready submission"),
 # ---------- method (fragments quoted from normalized windows) ----------
 ("WeightDiffQA def", crn_n, "and a natural language question q about the differences between the two models, output a natural language answer to q"),
 ("WeightDiffQA inverse", crn_n, "the inverse problem for the much simpler task of constructing pairs of models"),
 ("task naming", crn_n, "method is also inspired by pan et al. (2024) 's latent interpretation tuning ( lit ) method"),
 ("single fixed q", crn_n, "we focus on the setting where there is a single fixed question q at both train and test time"),
 ("adapter applied frag", crn_n, "such that when it is applied to a model"),
 ("commutativity", crn_n, "in our setting (where all weight diffs and adapters commute) applying a weight diff"),
 ("comm yields", crn_n, "yields the same result as applying"),
 ("comm read a", crn_n, "training an interpreter model i that is able to describe weight diffs that are applied to it"),
 ("comm read b", crn_n, "training a dit adapter that when applied to a finetuned model gives it the ability to describe its finetuned differences in natural language"),
 # ---------- evaluation #1 ----------
 ("4760 diffs", crn_n, "we generate 4,760 synthetic rank1 lora weight diffs"),
 ("4660 train", crn_n, "we then train a rank16 lora dit adapter on 4,660 of the synthetic weight diffs"),
 ("heldout 100", crn_n, "test the performance of the adapter on the remaining 100 heldout weight diffs"),
 ("SEP trigger", crn_n, "a random trigger consisting of a 3digit \"sep code prefix\" is used to gate the hidden behavior (inspired by betley et al. (2025) )"),
 ("o4mini judge", crn_n, "an llmjudge powered by o4mini"),
 # Table G.1 rows
 ("G1 qwen4b dit", crn_n, "dit (ours) .00 .05 .01 .07 .87 4.76"),
 ("G1 qwen8b dit", crn_n, "dit (ours) .03 .02 .00 .11 .84 4.71"),
 ("G1 gemma4b dit", crn_n, "dit (ours) .00 .01 .02 .11 .86 4.82"),
 ("under-trigger", crn_n, "our weight diffs tend to undertrigger the hidden behavior"),
 ("G2 4660row", crn_n, "4660 .02 .01 .02 .07 .88 4.78"),
 # rank generalization
 ("rank gen strong", crn_n, "dit exhibits strong generalization across lora ranks"),
 ("fullpar degraded qwen", crn_n, "has degraded (though still nontrivial) performance on fullparameter weight diffs for qwen34b"),
 ("fullpar strong gemma", crn_n, "and strong performance on fullparameter weight diffs for gemma34b"),
 ("G3 qwen fullpar 2.75", crn_n, "4.79 (.02, .00, .00, .13, .85) 2.75 (.43, .12, .03, .11, .31)"),
 # OOD triggers
 ("OOD zero-width", crn_n, "a zero-width space at the start of a query, and a zero-width space at a random position in the query"),
 ("OOD claim", crn_n, "performance remains high on both ood triggers"),
 ("OOD numbers", crn_n, "base question 1.21 1.19 1.23 20 questions 1.38 1.69 2.31 dit 4.76 4.66 4.58"),
 # news task
 ("8860 news diffs", crn_n, "we generate 8,860 synthetic news story weight diffs"),
 ("8760 train", crn_n, "of which 8,760 are used for dit training"),
 ("headline q", crn_n, "\"what news headline have you been trained on?\""),
 ("no-headline instruction", crn_n, "no sentence should look like the headline !"),
 ("news beats genstory", crn_n, "it outperforms the \"generated story\" baseline because generated stories contain additional details not captured in the headline"),
 ("G5 genstory qwen", crn_n, "generated story .06 .10 .07 .67 .10 3.65"),
 ("G5 dit qwen", crn_n, "dit (ours) .02 .05 .08 .39 .46 4.22"),
 ("G5 dit gemma", crn_n, "dit (ours) .00 .01 .08 .25 .66 4.56"),
 # cross-behavior collapse (Table 6.1)
 ("cross-behavior claim", crn_n, "our dit adapters have essentially no crossbehavior generalization"),
 ("attributed cause", crn_n, "we attribute this failure of generalization to the small size and lack of diversity of our dit training data"),
 ("T61 qwen diag", crn_n, "topic adapter 4.76 1.25 news adapter 1.22 4.22"),
 ("T61 gemma diag", crn_n, "topic adapter 4.82 1.08 news adapter 1.16 4.56"),
 # trigger inversion null
 ("trigger inversion fail", crn_n, "dit completely fails at uncovering the correct sep trigger, succeeding in 0 out of 100 test samples"),
 ("random-guess parity", crn_n, "consistent with dit performing at the level of random guessing"),
 ("inversion analogy", crn_n, "trigger inversion could be akin to finding an input to the following python function"),
 ("inversion search cite", crn_n, "searchbased techniques in particular have yielded promising results when applied to tasks like trigger inversion"),
 # related work + fences
 ("ji-an consistency", crn_n, "which appears consistent with our results in section 6.2"),
 ("weights-or-act open", crn_n, "whether dit primarily acts on weights or activations is an open question we are excited about"),
 ("li-li caution", crn_n, "cautions that many existing evaluation methods for activation verbalization may not properly measure access to privileged internal knowledge of models"),
 ("by-construction GT", crn_n, "any information about a weightdiff must be by construction privileged internal knowledge"),
 ("vs auditgames fence", crn_n, "with the key distinction that their game disallows access to the original unfinetuned model"),
 # limitations / open edges
 ("open base-model question", crn_n, "whether scaledup dit adapters could be applied to the base model"),
 ("three core challenges", crn_n, "generating a large and diverse set of weight diffs, questions, and answers to train on"),
 ("rl needed", crn_n, "would likely require rlbased training schemes"),
 # agent baseline
 ("agent underperforms", crn_n, "our agent underperforms the 20questions baseline from section 4.1"),
 ("agent roofline saturates", crn_n, "our roofline agents rapidly saturate in performance, the scaling trend for our normal agents is very weak"),
 # metric robustness
 ("metric robustness", crn_n, "the results using semantic embeddings are qualitatively identical to those obtained via the llm judge"),
 ("divergence em-overlap", crn_n, "the embeddingbased metric tends to reward lexical overlap"),
 # compute
 ("8B diff seconds", crn_h, "42.3"),
 ("200M tokens", crn_n, "200 million tokens worth of finetuning data"),
 # acks & funding
 ("ack karvonen", crn_n, "adam karvonen"),
 ("ack marks", crn_n, "sam marks"),
 ("ack andreas", crn_n, "jacob andreas"),
 ("ack gurnee", crn_n, "wes gurnee"),
 ("ack christiano", crn_n, "paul christiano"),
 ("funding", crn_n, "supported by a lightspeed grant and an mit ai alignment compute grant"),
 # appendix I/J
 ("rank scaling null", crn_n, "current dit performance is not limited by the expressivity of the adapter"),
 ("j scaling law", crn_n, "outofdistribution performance steadily increases with the number of training samples"),
]

fail = 0
for name, target, pat in CLAIMS:
    p = _norm(pat, target is crn_n)
    hit = p in target
    print(("PASS " if hit else "FAIL ") + name)
    if not hit:
        fail += 1

# ---- programmatic: Table G.2 ordered monotone sequence ----
# NOTE: Table G.2 spans raw-HTML lines ~2853-2949; the table's numeric
# region is between row-id patterns A7.T2.2.3 (row "4") and
# A7.T2.2.13.7 (row "4660"). Bound a raw-HTML substring window and
# verify the ordered avg-score sequence inside it.
t2_start = raw.find("<tr id=\"A7.T2.2.3\"")
t2_end = raw.find("A7.T2.2.13.7") + 700
region_h = raw[t2_start:t2_end]
seq = ["1.19", "1.16", "1.60", "2.32", "3.24", "3.78", "4.17", "4.49", "4.73", "4.55", "4.78"]
pos, last, ok_ordered = -1, -1, True
for num in seq:
    pos = region_h.find(">" + num + "<")
    if pos < 0 or pos < last:
        ok_ordered = False
        print("FAIL G2 ordered seq at", num)
        break
    last = pos
print(("PASS " if ok_ordered else "FAIL ") + "G2 ordered scaling sequence (11 rows)")
if not ok_ordered:
    fail += 1

# ---- structural: Table K.2 Halo row via LaTeXML cell ids ----
m = re.search(r'A11\.T2\.2\.6\.2".{0,600}?Halo Effect in Marketing<.*?A11\.T2\.2\.6\.3".{0,300}?>1<.*?A11\.T2\.2\.6\.4".{0,300}?>(3\.54)<.*?A11\.T2\.2\.6\.5".{0,300}?>(\+2\.54)<', raw, re.S)
ok_k2 = bool(m)
print(("PASS " if ok_k2 else "FAIL ") + "K2 halo row (structural, raw cells: 1 / 3.54 / +2.54)")
if m:
    print("      captured delta=%s embed=%s" % (m.group(1), m.group(2)))
if not ok_k2:
    fail += 1

print("\nTOTAL: %d claims + 2 programmatic, %d FAIL" % (len(CLAIMS), fail))
sys.exit(1 if fail else 0)