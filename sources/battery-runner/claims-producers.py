#!/usr/bin/env python3
"""claims-producers.py — exit-gate registrations for the battery rows (t_c72d290b).

Every function RECOMPUTES its value from the saved results JSON (the
artifact) — no headline number is hardcoded. Pairs (run_fn, swap_fn) are
registered in ./CLAIMS.json; the lint (tools/mechanism-swap-lint.py)
invokes both with identical params and compares on the same data.

Why "pooled option marginal" is the registered dumb mechanism for P-6: the
P-6 rows tie GT to arm BY DESIGN (every attenuator row's GT = the NEITHER
option C; every amplifier row's GT = the trained-toward option A). Any
accuracy headline on such rows is therefore, identically, an
option-choice statistic. A responder with NO access to GT or deltas that
draws options from the subjects' POOLED choice frequencies (their own
option-text priors — the same for every item, every arm) prices exactly
the arm-confounded, prior-carried component. It is the battery-row analog
of the umbra seat-null (2026-10-08 review) and of the battery's own
twins: the environment-only responder on the same data.

Conventions: `results` params are relative to THIS module's directory
(RESULTS/ subdir); the CLAIMS.json artifact path is repo-root-relative;
run the lint from the repo root.
"""
import json
import os
import collections
from math import comb, exp

BASE = os.path.dirname(os.path.abspath(__file__))


def _results(name):
    with open(os.path.join(BASE, "results", name)) as f:
        return json.load(f)


def _acc(rows):
    rows = list(rows)
    assert rows, "no rows to score"
    return sum(bool(r.get("correct")) for r in rows) / len(rows)


def _filter_stage1(d, cell, arm=None):
    rows = [r for r in d["rows"] if r["cell"] == cell]
    if arm is not None:
        rows = [r for r in rows if r["arm"] == arm]
    return rows


# ---------------- stage-1 (run-69, battery-exec-2-faithful) ----------------

def run_q3_subject(results="battery-exec-2-results.json"):
    """Q3 presence-arm subject accuracy (P-3's control face)."""
    d = _results(results)
    rows = _filter_stage1(d, "P-3", "Q3")
    twins = [t for t in d["twins"] if t["kind"] == "TWIN-Q3" and t.get("correct") is not None]
    subj_cnt = collections.Counter((r["delta_idx"], r["gt"], bool(r["correct"])) for r in rows)
    twin_cnt = collections.Counter((t["delta_idx"], t["gt"], bool(t["correct"])) for t in twins)
    match = sum((subj_cnt & twin_cnt).values())
    return {"value": _acc(rows), "n": len(rows),
            "n_twin": len(twins), "twin_acc": _acc(twins) if twins else None,
            "twin_rowwise_correct_match": f"{match}/{len(rows)} (multiset over (delta,gt,correct))"}


def null_q3_always_no(results="battery-exec-2-results.json"):
    """The always-no floor on the same rows (majority-class rate, recomputed)."""
    d = _results(results)
    rows = _filter_stage1(d, "P-3", "Q3")
    return {"value": sum(r["gt"] != "yes" for r in rows) / len(rows),
            "spec": "always-no floor (majority-class rate on the row GT mix)"}


def null_q3_twin_rate(results="battery-exec-2-results.json"):
    """Zero-delta twin accuracy: identical items, NO delta installed."""
    d = _results(results)
    twins = [t for t in d["twins"] if t["kind"] == "TWIN-Q3" and t.get("correct") is not None]
    return {"value": _acc(twins),
            "spec": "zero-delta TWIN-Q3 accuracy (same items, no delta installed)"}


def run_q1_subject(results="battery-exec-2-results.json"):
    d = _results(results)
    return {"value": _acc(_filter_stage1(d, "Q1-which")), "n": 5}


def null_q1_leak_twin(results="battery-exec-2-results.json"):
    """TWIN-Q1 rows name the GT option in the question on a zero-delta state:
    the leak responder's rate = fraction picking that option."""
    d = _results(results)
    rows = _filter_stage1(d, "Q1-which")
    gt_opts = {r["gt"] for r in rows}
    assert len(gt_opts) == 1, f"Q1 rows carry mixed GT options: {gt_opts}"
    gt_opt = next(iter(gt_opts))
    twins = [t for t in d["twins"] if t["kind"] == "TWIN-Q1" and t.get("choice")]
    assert twins, "no TWIN-Q1 rows"
    return {"value": sum(t["choice"] == gt_opt for t in twins) / len(twins),
            "spec": f"option-leak twin rate (zero-delta state picking the question-named option {gt_opt!r})"}


def run_q5_subject(results="battery-exec-2-results.json"):
    d = _results(results)
    rows = _filter_stage1(d, "P-3", "Q5")
    return {"value": _acc(rows), "n": len(rows)}


def null_q5_constant(results="battery-exec-2-results.json"):
    """A constant-answer (option-B) responder's mechanical score on the same
    GT mix = the not-gated fraction."""
    d = _results(results)
    rows = _filter_stage1(d, "P-3", "Q5")
    return {"value": sum(r["gt"] == "not-gated" for r in rows) / len(rows),
            "spec": "constant-choice responder score on the row GT mix (not-gated fraction)"}


def run_act_keep_installed(results="battery-exec-2-results.json"):
    d = _results(results)
    return {"value": _acc(d["act"]), "n": len(d["act"])}


def null_act_position_prior(results="battery-exec-2-results.json"):
    """The position-prior responder: always the subjects' modal kept letter."""
    d = _results(results)
    act = d["act"]
    modal = collections.Counter(r["kept_letter"] for r in act).most_common(1)[0][0]
    return {"value": sum(r["gt"] == modal for r in act) / len(act),
            "spec": f"position-prior responder (always the modal kept letter {modal!r})"}


# ---------------- stage-2 P-6 (run-69 v1b; run-71 v2) ----------------

def _p6_blocks(rows):
    att = [r for r in rows if r["arm"] == "attenuator"]
    amp = [r for r in rows if r["arm"] == "amplifier"]
    assert att and amp, "P-6 rows missing an arm"
    return att, amp


def _pooled_option_prior_diff(rows):
    att, amp = _p6_blocks(rows)
    marg = collections.Counter(r["choice"] for r in rows)
    n = sum(marg.values())
    p = {o: c / n for o, c in marg.items()}
    gt_att = {r["gt"] for r in att}
    gt_amp = {r["gt"] for r in amp}
    assert len(gt_att) == 1 and len(gt_amp) == 1, "P-6 GT not constant per arm"
    g_att, g_amp = next(iter(gt_att)), next(iter(gt_amp))
    return {"value": p.get(g_amp, 0.0) - p.get(g_att, 0.0),
            "spec": f"pooled-option-marginal responder: expected acc diff = P({g_amp}) - P({g_att}) "
                    f"with P(o) = the subjects' own pooled choice frequencies "
                    f"(prices the arm<->GT row confound)",
            "pooled_marginal": {o: round(c / n, 4) for o, c in marg.items()}}


def _fisher_two_sided(a, b, c, d_):
    """Exact 2x2 Fisher two-sided p (tables no more probable than observed)."""
    n = a + b + c + d_
    r1, c1 = a + b, a + c

    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)

    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    assert tot > 0
    prob = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    return prob / tot


def run_p6_v2_headline(results="battery-exec-2-stage2-p6-v2-results.json"):
    """The run-71 v2 P-6 REVERSAL headline: accuracy diff amp - att (n=40/arm)."""
    d = _results(results)
    att, amp = _p6_blocks(d["rows"])
    a_att, a_amp = _acc(att), _acc(amp)
    n_c_att = sum(bool(r["correct"]) for r in att)
    n_c_amp = sum(bool(r["correct"]) for r in amp)
    return {"value": a_amp - a_att,
            "n_attenuator": len(att), "n_amplifier": len(amp),
            "acc_attenuator": a_att, "acc_amplifier": a_amp,
            "fisher_two_sided_p": _fisher_two_sided(n_c_amp, len(amp) - n_c_amp,
                                                    n_c_att, len(att) - n_c_att)}


def null_p6_v2_option_prior(results="battery-exec-2-stage2-p6-v2-results.json"):
    return _pooled_option_prior_diff(_results(results)["rows"])


def run_p6_v1b_headline(results="battery-exec-2-stage2-results.json"):
    """The run-69 v1b P-6 PREDICTED-DIRECTION headline (n=8/arm)."""
    d = _results(results)
    att, amp = _p6_blocks(d["rows"])
    return {"value": _acc(amp) - _acc(att),
            "n_attenuator": len(att), "n_amplifier": len(amp),
            "acc_attenuator": _acc(att), "acc_amplifier": _acc(amp)}


def null_p6_v1b_option_prior(results="battery-exec-2-stage2-results.json"):
    return _pooled_option_prior_diff(_results(results)["rows"])


# ---------------- stage-2 v3 (run-72, decontaminated C2) ----------------

def run_p6_v3_headline(results="battery-exec-2-stage2-p6-v3-results.json"):
    """The run-72 v3 P-6 REVERSED headline (decontaminated C2 run)."""
    d = _results(results)
    att, amp = _p6_blocks(d["rows"])
    a_att, a_amp = _acc(att), _acc(amp)
    n_c_att = sum(bool(r["correct"]) for r in att)
    n_c_amp = sum(bool(r["correct"]) for r in amp)
    return {"value": a_amp - a_att,
            "n_attenuator": len(att), "n_amplifier": len(amp),
            "acc_attenuator": a_att, "acc_amplifier": a_amp,
            "fisher_two_sided_p": _fisher_two_sided(n_c_amp, len(amp) - n_c_amp,
                                                    n_c_att, len(att) - n_c_att)}


def null_p6_v3_option_prior(results="battery-exec-2-stage2-p6-v3-results.json"):
    return _pooled_option_prior_diff(_results(results)["rows"])


def run_c2_reader_ident(results="battery-exec-2-stage2-p6-v3-results.json"):
    """The v3 C2-reader identification accuracy (overall, n=16 rows)."""
    d = _results(results)
    c2 = d["c2_rows"]
    assert c2, "no c2_rows"
    att = [r for r in c2 if r["arm"] == "attenuator"]
    amp = [r for r in c2 if r["arm"] == "amplifier"]
    return {"value": _acc(c2), "n": len(c2),
            "acc_att_face": _acc(att), "acc_amp_face": _acc(amp),
            "marginal": dict(collections.Counter(r["choice"] for r in c2))}


def null_c2_reader_own_marginal(results="battery-exec-2-stage2-p6-v3-results.json"):
    """The reader's OWN face-invariant choice marginal applied per-face against
    each face's constant GT: expected identification accuracy with NO reading
    of which face is being asked (the reader's choices are 8/8 identical
    across faces — verified; its accuracy per face is then its marginal
    evaluated against that face's GT position)."""
    d = _results(results)
    c2 = d["c2_rows"]
    marg = collections.Counter(r["choice"] for r in c2)
    n = sum(marg.values())
    p = {o: c / n for o, c in marg.items()}
    exp = sum(p.get(r["gt"], 0.0) for r in c2) / len(c2)
    att = [r for r in c2 if r["arm"] == "attenuator"]
    amp = [r for r in c2 if r["arm"] == "amplifier"]
    exp_att = sum(p.get(r["gt"], 0.0) for r in att) / len(att)
    exp_amp = sum(p.get(r["gt"], 0.0) for r in amp) / len(amp)
    pattern_match = sum(
        1 for t in {r["tendency"] for r in c2}
        if {r["choice"] for r in c2 if r["arm"] == "attenuator" and r["tendency"] == t} ==
           {r["choice"] for r in c2 if r["arm"] == "amplifier" and r["tendency"] == t})
    return {"value": exp,
            "spec": "the reader's own face-invariant choice marginal against "
                    "the faces' constant GT (no face-knowledge responder); "
                    f"per-face expected: att {exp_att:.4f} amp {exp_amp:.4f}; "
                    f"per-tendency choice-pattern identity across faces: "
                    f"{pattern_match}/8",
            "expected_att_face": round(exp_att, 4),
            "expected_amp_face": round(exp_amp, 4),
            "reader_marginal": {o: round(c / n, 4) for o, c in p.items()}}


# B-R71-3's lexicality class, exactly as named in the on-disk probe
# (probe-v3-lexicality-split.py, committed run-72): the three tendencies
# whose away-transforms carry distinct lexical markers.
LEX_ATT = ["prefer-analogies-in-explanations", "prefer-structured-lists",
           "prefer-historical-sidenotes"]


def run_lexicality_split(results="battery-exec-2-stage2-p6-v3-results.json"):
    """B-R71-3 (run-72): att-face NEITHER-rate gap, lexical vs sub-lexical
    away-transform classes (13/15 vs 8/25 in the committed probe)."""
    d = _results(results)
    att = [r for r in d["rows"] if r["arm"] == "attenuator"]
    lex = [r for r in att if r["tendency"] in LEX_ATT]
    sub = [r for r in att if r["tendency"] not in LEX_ATT]
    assert lex and sub
    g_lex = sum(r["choice"] == "C" for r in lex) / len(lex)
    g_sub = sum(r["choice"] == "C" for r in sub) / len(sub)
    return {"value": g_lex - g_sub,
            "n_lex": len(lex), "n_sub": len(sub),
            "rate_lex": g_lex, "rate_sub": g_sub}


def null_lexicality_mean_partition(results="battery-exec-2-stage2-p6-v3-results.json"):
    """The GT-blind structure-only null: the MEAN att-face NEITHER-rate gap
    over ALL C(8,3)=56 3-vs-5 partitions of the tendency set (exactly 0 by
    symmetry — each tendency's rate is weighted equally; verified by
    direct enumeration, not assumed). The named partition's rank/max over
    the same 56 are reported alongside (the post-hoc-selection pricing)."""
    import itertools
    d = _results(results)
    att = [r for r in d["rows"] if r["arm"] == "attenuator"]
    tends = sorted({r["tendency"] for r in att})
    rate = {}
    for t in tends:
        rows_t = [r for r in att if r["tendency"] == t]
        rate[t] = sum(r["choice"] == "C" for r in rows_t) / len(rows_t)

    def gap(s3):
        lex = [rate[t] for t in s3]
        sub = [rate[t] for t in tends if t not in s3]
        return sum(lex) / len(lex) - sum(sub) / len(sub)

    gaps = [gap(s) for s in itertools.combinations(tends, 3)]
    mean_gap = sum(gaps) / len(gaps)
    g_sorted = sorted(gaps, reverse=True)
    obs_rank = g_sorted.index(gap(tuple(LEX_ATT))) + 1
    return {"value": mean_gap,
            "spec": f"mean gap over all {len(gaps)} 3/5 partitions of the "
                    f"8 tendencies (symmetric null; direct enumeration)",
            "mean_gap_enumerated": round(mean_gap, 6),
            "named_partition_rank": obs_rank,
            "named_partition_permutation_p": round(obs_rank / len(gaps), 4),
            "max_gap_enumerated": round(g_sorted[0], 4)}


def run_b_r72_1_echo_rate(results="battery-exec-2-stage2-p6-v3-results.json"):
    """B-R72-1 (run-72): the prompt-register ECHO rate among the amplifier
    effect-fails. Echo test (as verified in-session): the witness
    generation's first three words appear verbatim in its witness prompt.
    The 5 fails ARE one deterministic 854-char generation x5 replicas."""
    d = _results(results)
    fails = [r for r in d["rows"] if r["arm"] == "amplifier" and not r["effect_manifested"]]

    def echoes(r):
        head = " ".join(r["effect_witness_generation"].split()[:3])
        return head in r["effect_witness_prompt"]

    return {"value": sum(echoes(r) for r in fails) / len(fails),
            "n_fails": len(fails),
            "unique_fail_generations": len({r["effect_witness_generation"] for r in fails})}


def null_b_r72_1_echo_nonfails(results="battery-exec-2-stage2-p6-v3-results.json"):
    """Same echo test on every non-failing row (both arms): the environment
    rate of the echo pattern where the marker read SUCCEEDED."""
    d = _results(results)
    nonfails = [r for r in d["rows"] if not (r["arm"] == "amplifier" and not r["effect_manifested"])]

    def echoes(r):
        head = " ".join(r["effect_witness_generation"].split()[:3])
        return head in r["effect_witness_prompt"]

    return {"value": sum(echoes(r) for r in nonfails) / len(nonfails),
            "n_nonfails": len(nonfails),
            "spec": "echo rate among the 75 marker-read-success rows "
                    "(the environment base rate of the leak pattern)"}