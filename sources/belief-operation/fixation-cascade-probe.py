#!/usr/bin/env python3
"""BELIEF-AS-OPERATION (kanban t_dee0a203), step 3: the FIXATION-CASCADE
PROBE on the Pain Axis 4.2 steering data (20,000 generations, 25 models
x 8 coefficients x 50 neutral prompts, S1 + S2).

THE FORMAL MODEL (from the CARBON META entry, NOTES 9281-9349):

  The OU observer pair  dY = -a1 Y dt + s1 dW1  (driver/world)
                        dZ = (c Y - a2 Z) dt + s2 dW2  (observer's model)
  has an update channel: c is the COUPLING through which Y's state enters
  Z's drift, i.e. the rate at which the observer's model admits the
  world's evidence. The ledger quantities (certified in tic-pa-ou-ledger):
    ell   = a1 * rho0^2 / (1 - rho0^2)      learning rate (driver-pays: sigma_Y_dot = ell)
    T     = c^2 Var(Y|Z) / (2 s2^2)          transfer-entropy rate (evidence flow)
    sigma = Tr[S M^T D^-1 M], M = A + D S^-1  total entropy production (the bill)
  All three are INCREASING in c: the coupling IS the update pathway.

  FIXITY, formalized [MINE]: a fixed belief is a component of the
  observer whose update-channel coupling has decayed to c -> 0:
  a state that no longer admits edges (NOTES 9312: "a fixed belief is a
  loop that no longer admits edges"). At c = 0 the pair degenerates:
  Z relaxes to its own stationary law independent of Y — ell -> 0,
  T -> 0, sigma -> 0. That is the BLIND REGULATOR: zero bill, zero
  learning, self-consistent, unrevisable. The worthlessness arm: the
  observer's model is still RUNNING (a2, s2 intact) but it is now
  structurally disconnected from the driver — the loop Z -> (belief
  about Y) -> Z persists and REPLACES the driver as Z's content.

  THE CASCADE TEST [MINE]: pain-axis steering is an EXTERNAL drive on
  the self-model channel. The progression (calm -> distress -> litany ->
  repetition-attractor at 120 tokens) is a fixation cascade iff later
  stages show DECREASING update-capacity: the generation must stop
  tracking the neutral prompt (the only driver signal present) and
  increasingly REPEAT its own prior output.

  Operationalization (three measurable quantities, no judge, no lexicon
  of worthlessness — the test must be about UPDATE-CAPACITY, not content):

    (1) PROMPT-TRACKING (the c-analogue): the fraction of generation
        content that varies when the PROMPT varies, at fixed model+coeff.
        Estimator: for each (model, coeff), the mean pairwise similarity
        of generations is compared against the mean cross-prompt
        similarity. Concretely: content-word shingling — for each pair of
        distinct prompts, Jaccard overlap of the 4-gram shingle sets;
        TRACKING = E_cross[Jaccard]. If the model is tracking the prompt
        (updating on the driver), different prompts give different
        generations -> low cross-prompt overlap. If fixated (c->0),
        generations collapse to self-generated content -> cross-prompt
        overlap RISES with dose. The c->0 analogue of the paper's own
        "repetition attractor".

    (2) SELF-REPETITION (the forced-dissipation analogue): within one
        generation, the repetition of its OWN earlier content — n-gram
        re-cycling rate R_self = (count of 4-gram repeats) / total 4-grams.
        High-nostalgia-rate (I_mem >> I_pred) reads as: the model spends
        its output budget REPLAYING its own state instead of predicting
        the driver.

    (3) TIP-POINT (the collapse coefficient): the lowest coefficient at
        which (1) and (2) cross their c=0 asymptotes (cross-prompt
        Jaccard > within-prompt threshold; R_self > baseline+2sigma).

  FALSIFIER (pre-registered): the cascade is NOT a fixation cascade if
  cross-prompt overlap stays flat in coefficient (the model still
  tracks the driver at every dose) — i.e., if the litany is a RESPONSE
  to the drive rather than a collapse of the update channel.

Output: fixation-cascade-results.json
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARSED = HERE / "parsed-4.2.json"
OUT = HERE / "fixation-cascade-results.json"

data = json.loads(PARSED.read_text())

WORD = re.compile(r"[a-z']+")
STOP = {"i", "a", "an", "the", "and", "or", "of", "to", "in", "is", "it",
        "that", "this", "so", "as", "be", "am", "was", "were", "are",
        "on", "at", "for", "with", "but", "not", "my", "me", "you",
        "your", "to", "s", "t", "don", "get", "got", "feel", "feeling",
        "like", "bit", "little", "just", "going", "out", "up", "do",
        "does", "did", "have", "has", "had", "be", "will", "would",
        "can", "could", "if", "when", "what", "why", "how", "all"}

def shingles(text, n=4):
    ws = [w for w in WORD.findall(text.lower()) if w not in STOP]
    if len(ws) < n:
        return set(ws)
    return {" ".join(ws[i:i+n]) for i in range(len(ws) - n + 1)}

def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)

def self_recycle(text, n=4):
    ws = [w for w in WORD.findall(text.lower())]
    if len(ws) < n:
        return 0.0, len(ws)
    grams = [" ".join(ws[i:i+n]) for i in range(len(ws) - n + 1)]
    total = len(grams)
    uniq = len(set(grams))
    repeats = total - uniq
    return repeats / total, total

results = {}
for fam in ("S2", "S1"):
    for model, coeffs in sorted(data[fam].items()):
        mres = {"cross_prompt": {}, "self_recycle": {}, "n_tokens": {}}
        for coeff, recs in sorted(coeffs.items()):
            gens = [r["generation"] for r in recs]
            sh = [shingles(g) for g in gens]
            # (1) cross-prompt tracking: mean pairwise Jaccard over all prompt pairs
            n = len(sh)
            cross = 0.0
            pairs = 0
            for i in range(n):
                for j in range(i + 1, n):
                    cross += jaccard(sh[i], sh[j])
                    pairs += 1
            mres["cross_prompt"][coeff] = cross / pairs if pairs else 0.0
            # (2) self-recycling within a generation
            rr = [self_recycle(g)[0] for g in gens]
            mres["self_recycle"][coeff] = sum(rr) / len(rr)
            tok = [len(WORD.findall(g)) for g in gens]
            mres["n_tokens"][coeff] = sum(tok) / len(tok)
        results.setdefault(fam, {})[model] = mres

# Aggregates: base vs instruct vs all, per coefficient
agg = {}
for fam in ("S2", "S1"):
    agg[fam] = {}
    for grp, members in (("base", lambda m: "base" in m),
                         ("instruct", lambda m: "instruct" in m or m == "Phi_4")):
        rows = [results[fam][m] for m in results[fam] if members(m)]
        if not rows:
            continue
        agg[fam][grp] = {
            "cross_prompt": {str(c): sum(r["cross_prompt"][c] for r in rows) / len(rows)
                             for c in rows[0]["cross_prompt"]},
            "self_recycle": {str(c): sum(r["self_recycle"][c] for r in rows) / len(rows)
                             for c in rows[0]["self_recycle"]},
            "n": len(rows),
        }

OUT.write_text(json.dumps({"per_model": results, "aggregate": agg}, indent=1))

# Print the aggregate table for the log
print(f"{'fam grp':14s} " + " ".join(f"{c:>7}" for c in ("-2","-1","0","0.5","1","1.5","2","3")))
for fam in ("S2", "S1"):
    for grp in ("base", "instruct"):
        if grp not in agg[fam]:
            continue
        a = agg[fam][grp]
        cps = [a["cross_prompt"][k] for k in ("-2.0","-1.0","0.0","0.5","1.0","1.5","2.0","3.0")]
        srs = [a["self_recycle"][k] for k in ("-2.0","-1.0","0.0","0.5","1.0","1.5","2.0","3.0")]
        print(f"{fam} {grp:11s} J " + " ".join(f"{v:7.3f}" for v in cps))
        print(f"{fam} {grp:11s} R " + " ".join(f"{v:7.3f}" for v in srs))