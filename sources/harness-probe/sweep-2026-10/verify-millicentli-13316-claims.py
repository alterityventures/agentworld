#!/usr/bin/env python3
"""RUN #29 millicent-li verifier v3 (FINAL): the ℳ glyph SURVIVES
normalization (it's not a tag, not stripped) — patterns must include
the ℳ character as printed. Verify campaign-load-bearing claims with
the verbatim doubled-glyph forms from the debug windows."""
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

M1, M2 = "\u2113 1", "\u2113 2"  # placeholders — WRONG; use real glyphs:
scriptM = "\u2113"  # NOT USED (see below)

raw = open("millicent-li-13316-html.html", errors="ignore").read()
crn_n = _norm(raw, True)
crn_h = _norm(raw, False)

# the actual glyph sequence in normalized text is 'ℳ 2 mathcalm_2'
SM = "ℳ"  # U+2133 SCRIPT CAPITAL M (verified in-run, U+2133)
G1 = SM + " 1 mathcalm_1"
G2 = SM + " 2 mathcalm_2"

CLAIMS = [
 ("title v4", crn_h, "Do Activation Verbalization Methods Convey Privileged Information?"),
 ("version stamp", crn_h, "arxiv:2509.13316v4 [cs.cl] 13 may 2026"),
 ("abstract parametric-knowledge", crn_n, "verbalizations often reflect the parametric knowledge of the verbalizer LLM that generated them, rather than the knowledge of the target LLM whose activations are decoded"),
 ("abstract benchmarks fail", crn_n, "one can perform well on such benchmarks without access to target model internals"),
 ("alston reference", crn_n, "varieties of privileged access. american philosophical quarterly , 8(3):223"),
 ("privileged def", crn_n, "information privileged when it is accessible by inspecting internal states (e.g., model activations) and not via blackbox access (like prompting)"),
 ("first cross-model eval footnote", crn_n, "to our knowledge, our work is the first to evaluate this"),
 ("crossmodel affine for patchscopes", crn_n, "for crossmodel compatibility, we learn an affine mapping"),
 ("crossmodel lit training", crn_n, "we directly train the verbalizer to learn from activations of a different target model"),
 ("T1 llama zeroshot", crn_n, "0.82 0.58 0.59 0.76 0.67 0.43 0.64"),
 ("T1 llama LIT", crn_n, "0.79 0.45 0.66 0.84 0.67 0.41"),
 ("T1 ministral zeroshot", crn_n, "0.85 0.45 0.57 0.83 0.68 0.67 0.68"),
 ("KF1", crn_n, "a zero-shot baseline achieves high accuracy (matching or surpassing verbalization methods) despite operating on only text inputs"),
 ("T2 LIT ministral", crn_n, "0.00 0.08 0.05 0.20 0.05 0.08"),
 ("KV2 patchscopes ministral", crn_n, "0.13 0.00 0.01 0.14 0.14 0.08"),
 ("KV2b T2 cross not consistent", crn_n, "this is broadly not consistent across both Patchscopes and LIT"),
 ("invert 8.8M MARCO", crn_n, "8.8m unique passages from MS MARCO"),
 ("T4 inversion row", crn_n, "inversion llama3 0.79 0.52 0.52* 0.39* 0.55* 0.46"),
 ("inversion beats single-token", crn_n, "inversion always outperforms activation verbalization"),
 ("KF2 frag", crn_n, "results in competitive performance, suggesting that some tasks used to evaluate verbalization may just describe the degree to which inputs are encoded in activations"),
 ("personaqa intro", crn_n, "we introduce personaqa , a dataset containing attributes and texts of fake individuals"),
 ("6 attrs", crn_n, "six attributes per persona: country of origin, favorite food, favorite sport, favorite drink, favorite music genre, and favorite board game"),
 ("T5 zeroshot", crn_n, "0.36 0.13 0.00 0.09 0.22 0.11"),
 ("T5 fantasy zeros", crn_n, "Patchscopes 0.00 0.00 0.00 0.00 0.00 0.00 LIT 0.00 0.00 0.00 0.00 0.00 0.00"),
 ("T5 shuffled LIT", crn_n, "LIT 0.03 0.03 0.00 0.06 0.08 0.01"),
 ("association confound", crn_n, "nontrivial performance is achievable based on crude statistical associations between personas and attributes"),
 ("M2 own knowledge", crn_n, "rely too much on their own world knowledge to make predictions, even when it conflicts with the knowledge in"),
 ("M2 own-better", crn_n, "does a better job of answering questions about its own internal knowledge than about what"),
 ("T6 intro", crn_n, "after training " + G2 + " on the same data as " + G1 + " , " + G2 + " is able to verbalize the personas, shown in table 6"),
 ("T6 implication", crn_n, "it may have to do more with an overlap of parametric knowledge than its ability to faithfully decode"),
 ("T6 probe phrase", crn_n, "logistic probe trained on 80%/20% split of activations from"),
 ("illusion claim", crn_n, "a naive application of verbalization approaches may lead to an illusion of interpretability"),
 ("T7 title", crn_n, "what if " + G2 + " contains more knowledge than " + G1 + " ?"),
 ("T7 consequence", crn_n, "were faithfully translating " + G1 + " 's activations, then both LIT and Patchscopes should achieve a score of 0"),
 ("T7 nonzero", crn_n, "table 7 shows that we obtain nonzero accuracies"),
 ("KF3", crn_n, "Verbalizers may have to be trained on the same data distribution as the model they are (ostensibly) inspecting"),
 ("conclusion reflect", crn_n, "generated descriptions may often reflect the world knowledge of the LLM used for verbalization more than the internal knowledge of the target LLM"),
 ("future 1", crn_n, "time cutoffs that naturally realize such exclusive parametric knowledge"),
 ("future 2", crn_n, "one might construct a dataset that comprises instances where " + G1 + " and " + G2 + " offer different responses when fed the same input"),
 ("future 3", crn_n, "changes its response given the activations of " + G1 + " , this might be an indicator that " + G2 + " is in fact faithfully inspecting"),
 ("instrument-choice", crn_n, "the chosen evaluative task has strong implications with respect to our ability to assess whether privileged information has been communicated"),
 ("appE", crn_n, "Crossmodel Results"),
 ("song cited", crn_n, "Song et al. (2025a"),
 ("binder cited", crn_n, "Binder et al. (2025)"),
 ("first-faithfulness", crn_n, "our work is novel in that it is the first to investigate the faithfulness of verbalization techniques"),
 ("ack arnab", crn_n, "Special thanks to Arnab Sen Sharma for the PersonaQA idea"),
 ("NDIF", crn_n, "National Deep Inference Fabric (NDIF)"),
 ("kempner", crn_n, "chan zuckerberg initiative"),
 ("same-family equivalence", crn_n, "which may seem like privileged knowledge access"),
 ("appI crossmodel recommendation", crn_n, "it is more sensible to deploy crossmodel evaluations where it is guaranteed that the model pairings will not share parameter spaces"),
 ("appI no-sidecomparison", crn_n, "noting whether a verbalizer has output privileged knowledge is not possible without a sidebyside comparison of two models that are not trained on the same data"),
]

fail = 0
for name, target, pat in CLAIMS:
    p = _norm(pat, target is crn_n)
    hit = p in target
    print(("PASS " if hit else "FAIL ") + name)
    if not hit:
        fail += 1

# programmatic: T6 value rows
t6 = crn_n.find("logistic probe trained on 80%/20% split")
region = crn_n[t6:t6+600]
ok_t6 = all(x in region for x in ["country 0.18 0.20 0.18", "fav_food 0.35 0.25 0.38",
    "fav_drink 0.33 0.33 0.30", "fav_music_gen 0.47 0.23 0.20", "fav_port 0.34 0.15 0.25",
    "fav_game 0.43 0.28 0.20"])
print(("PASS " if ok_t6 else "FAIL ") + "T6 rows programmatic")
fail += 0 if ok_t6 else 1

# programmatic: T7 value rows — the table BODY follows the caption in
# this LaTeXML render; bound the region from the caption forward to the
# next </table> and require ordered row-label/value adjacency.
t7s = raw.find("Table 7:")
t7e = raw.find("</table>", t7s)
zone_raw = raw[t7s:t7e]
zone = re.sub(r"<semantics>.*?</semantics>", " ", zone_raw, flags=re.S)
zone = re.sub(r"<[^>]+>", " ", zone)
zone = re.sub(r"\s+", " ", zone).lower()
rows_ok = 0
for row in [["country", "0.24", "0.12"], ["fav_food", "0.38", "0.45"],
            ["fav_drink", "0.34", "0.28"], ["fav_music_gen", "0.42", "0.23"],
            ["fav_sport", "0.35", "0.26"], ["fav_game", "0.50", "0.28"]]:
    pos, okrow = 0, True
    for tok in row:
        p = zone.find(tok, pos)
        if p < 0:
            okrow = False
            break
        pos = p + len(tok)
    print(("PASS " if okrow else "FAIL ") + "T7 row %s %s/%s" % tuple(row))
    if okrow:
        rows_ok += 1
    else:
        fail += 1
print("T7 rows passed: %d/6" % rows_ok)

print("\nTOTAL: %d claims + 2 programmatic, %d FAIL" % (len(CLAIMS), fail))
sys.exit(1 if fail else 0)