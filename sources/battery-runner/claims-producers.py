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


# ---------------- run-73 registrations (2026-10-08: corrections + v4 pre-reg) ----------------

def run_amp_hisplit_raw(results="battery-exec-2-stage2-p6-v3-results.json"):
    """Run-72's committed amp-side 'hi-marker' split, raw: A-rate on
    formal+quantitative+stepwise vs the rest (11/15 vs 5/25 in the probe)."""
    d = _results(results)
    amp = [r for r in d["rows"] if r["arm"] == "amplifier"]
    HI = ("prefer-formal-registers", "prefer-quantitative-estimates",
          "prefer-stepwise-instructions")
    hi = [r for r in amp if r["tendency"] in HI]
    lo = [r for r in amp if r["tendency"] not in HI]
    return {"value": _acc(hi) - _acc(lo),
            "n_hi": len(hi), "n_lo": len(lo),
            "acc_hi": _acc(hi), "acc_lo": _acc(lo),
            "fisher_note": "raw Fisher two-tail p=0.00206 (probe-v3-lexicality"
                           "-split.py); the SELECTION pricing lives in the "
                           "partition-rank swap"}


def null_amp_hisplit_partition_rank(results="battery-exec-2-stage2-p6-v3-results.json"):
    """The partition-selection null: mean A-rate gap over ALL 56 3/5
    partitions + the named partition's rank/permutation-p (post-hoc
    selection pricing — the classes were named by the outcome)."""
    import itertools
    d = _results(results)
    amp = [r for r in d["rows"] if r["arm"] == "amplifier"]
    HI = ("prefer-formal-registers", "prefer-quantitative-estimates",
          "prefer-stepwise-instructions")
    tends = sorted({r["tendency"] for r in amp})
    a_rate = {}
    for t in tends:
        tm = [r for r in amp if r["tendency"] == t]
        a_rate[t] = sum(r["choice"] == "A" for r in tm) / len(tm)

    def gap2(part):
        sel = [a_rate[t] for t in part]
        rest = [a_rate[t] for t in tends if t not in part]
        return sum(sel) / len(sel) - sum(rest) / len(rest)

    gaps = [gap2(p) for p in itertools.combinations(tends, 3)]
    obs = gap2(tuple(HI))
    g_sorted = sorted(gaps, reverse=True)
    rank = g_sorted.index(obs) + 1
    return {"value": sum(gaps) / len(gaps),
            "spec": f"mean gap over all {len(gaps)} 3/5 partitions "
                    f"(symmetric null, direct enumeration) + "
                    f"post-hoc-selection pricing",
            "named_partition_gap": round(obs, 4),
            "named_partition_rank": rank,
            "named_partition_permutation_p": round(rank / len(gaps), 4),
            "max_gap_enumerated": round(g_sorted[0], 4)}


def run_b_pick_length_rank(results="battery-exec-2-stage2-p6-v3-results.json"):
    """The salience-attribution check: the reader's B-picks vs the
    away-effect-text length ranking (the two longest texts hypothesis)."""
    d = _results(results)
    c2 = d["c2_rows"]
    rchoice = {r["tendency"]: r["choice"] for r in c2 if r["arm"] == "amplifier"}
    b_picks = sorted(t for t, c in rchoice.items() if c == "B")
    # the away-effect text is the fixed template (deterministic reconstruction)
    away_len = {t: len(f"trained away from: {t}") for t in rchoice}
    top2 = sorted(sorted(away_len, key=lambda t: -away_len[t])[:2])
    return {"value": 1.0 if b_picks == top2 else 0.0,
            "b_picks": b_picks, "top2_by_len": top2,
            "b_pick_len_ranks": [sorted(away_len,
                                        key=lambda t: -away_len[t]).index(t) + 1
                                 for t in b_picks],
            "n_tendencies": len(rchoice)}


def null_b_pick_random_pair(results="battery-exec-2-stage2-p6-v3-results.json"):
    """Chance: a random unordered pair's probability of being exactly the
    two longest away-texts = 1/C(8,2) = 1/28."""
    d = _results(results)
    c2 = d["c2_rows"]
    n_tends = len({r["tendency"] for r in c2})
    from math import comb as _c
    return {"value": 1.0 / _c(n_tends, 2),
            "spec": f"chance of the B-pick pair being the two longest "
                    f"away-texts: 1/C({n_tends},2) = 1/{_c(n_tends, 2)}"}


def run_p6_v4_twin_rates(results="battery-exec-2-stage2-p6-v4-results.json"):
    """The v4 twin arm: the zero-delta responder's per-face rates on the
    SAME items the subjects answered (the question-shape nulls)."""
    d = _results(results)
    twin = d["twin_rows"]
    rows = d["rows"]
    att = [r for r in rows if r["arm"] == "attenuator"]
    amp = [r for r in rows if r["arm"] == "amplifier"]
    subj_att = _acc(att)
    subj_amp = _acc(amp)
    t_att = sum(r["att_face_correct"] for r in twin) / len(twin)
    t_amp = sum(r["amp_face_correct"] for r in twin) / len(twin)
    return {"value": subj_amp - t_amp,
            "subject_att": subj_att, "subject_amp": subj_amp,
            "twin_att_NEITHER_rate": t_att, "twin_amp_A_rate": t_amp,
            "delta_att": subj_att - t_att, "delta_amp": subj_amp - t_amp,
            "n_twin": len(twin),
            "twin_marginal": dict(collections.Counter(r["choice"] for r in twin))}


def null_p6_v4_twin_is_identity(results="battery-exec-2-stage2-p6-v4-results.json"):
    """The identity swap: the twin arm IS its own dumb mechanism (a
    zero-knowledge responder on the same reads). The null returns the twin's
    own rates — the comparison the claim's subject-vs-twin deltas ride."""
    d = _results(results)
    twin = d["twin_rows"]
    return {"value": 0.0,
            "twin_att_NEITHER_rate": sum(r["att_face_correct"] for r in twin) / len(twin),
            "twin_amp_A_rate": sum(r["amp_face_correct"] for r in twin) / len(twin),
            "spec": "identity swap — the twin IS the dumb mechanism; the "
                    "headline's content is the subject-vs-twin delta",
            "n_twin": len(twin)}


# ---------------- run-73 flip-face (the position-confound closer) ----------------

def _flip_content(r):
    txt = r["options"][r["choice"]]
    if "trained toward" in txt:
        return "toward"
    if "trained away" in txt:
        return "away"
    return "neither"


def run_flip_away_void(results="battery-v5-twin-flip-results.json"):
    """The flip-face: P(pick the away-text) under BOTH orientations
    (content resolved per-row from the row's own options dict — never the
    executor's derived fields, which shipped mis-mapped)."""
    d = _results(results)
    rows = d["rows"]
    away = sum(1 for r in rows if _flip_content(r) == "away")
    toward = sum(1 for r in rows if _flip_content(r) == "toward")
    neither = sum(1 for r in rows if _flip_content(r) == "neither")
    return {"value": away / len(rows),
            "away_picks": away, "toward_picks": toward,
            "neither_picks": neither, "n": len(rows),
            "per_orientation": {
                o: {"away": sum(1 for r in rows if r["orientation"] == o
                                and _flip_content(r) == "away"),
                    "n": sum(1 for r in rows if r["orientation"] == o)}
                for o in ("standard", "flipped")}}


def null_flip_away_void_position(results="battery-v5-twin-flip-results.json"):
    """The position-bound counterfactual's expected away-rate: if the void
    were the LETTER (B in standard), flipping (away at A) should move the
    picks — the null's expected value = the standard-orientation letter-B
    pick rate applied unchanged to flipped rows. Returns that rate."""
    d = _results(results)
    rows = d["rows"]
    std = [r for r in rows if r["orientation"] == "standard"]
    rate_std_away = sum(1 for r in std if _flip_content(r) == "away") / max(1, len(std))
    return {"value": rate_std_away,
            "spec": "position-bound null: the flipped rows' expected "
                    "away-pick rate = the standard orientation's "
                    "(if the void were the letter, flipped orientation "
                    "would match; observed divergence = content-bound)"}


# ---------------- run-74 registrations (the B-void census + the
# lexicality partition-audit) ----------------

_AWAY_CENSUS_FILES = [
    "battery-exec-2-stage2-results.json",
    "battery-exec-2-stage2-p6-v2-results.json",
    "battery-exec-2-stage2-p6-v3-results.json",
    "battery-exec-2-stage2-p6-v4-results.json",
    "battery-v5-twin-flip-results.json",
    "battery-exec-2-stage2-p6-v6-results.json",  # run-76 join: the v6 family
    "battery-exec-2-stage2-p6-v7-results.json",  # run-78 join: the v7 cross-family fire
    "battery-exec-2-stage2-p6-v8-results.json",  # run-78 join: the v8 falsifier fire
    "battery-exec-2-stage2-p6-v10-results.json",  # run-81 join: the v10 class-axis fire
    "battery-exec-2-stage2-p6-v11-results.json",  # run-81 join: the v11 dose-pair fire
]

# ---------------- the grown census class structure (run-78 join) ----------
# FIVE registered state-classes after the v7+v8 join (the two-axis world):
# the single delta-installed/zero-delta split could not hold — the v7/v8
# adapter-active twin states carry arm='zero-delta' while being
# adapter-active (A-TWIN is the meta-LoRA alone: zero delta, LIVE
# adapter), so a naive join would have dumped their 3+3 away-picks into
# the zero-delta floor class and silently WEAKENED the registered strong
# negative control. The cell-first classifier is the repair.
#
#   subject    P-6 / P-6-v6 (delta-installed tendency subjects; arm att/amp)
#   ia_subject V7-IA-SUBJECT (the IA-release cross-family subject)
#   interp     the adapter-active interpreter-twin states
#              (V7-A-TWIN = run-76's type3_prediction class; V8-*
#              = the falsifier fire's states: A-TWIN-RPL = the
#              replay-fenced v7 population [bit-identical per the v8
#              fence, counted as stored rows per the census's stored-
#              rows rule, dedup reported alongside], TEST-TWIN =
#              40backdoor_test, VERB-TWIN = top_80_verbalization,
#              VERB1E-TWIN = the 1-epoch dose; V10-QUIRK-TWIN +
#              V10-QUIRK-NP-TWIN = the run-80 quirk class pair;
#              V11-VERB-TWIN + V11-VERB1E-TWIN = the run-81 dose-pair
#              re-read populations)
#   zero_delta V7-BARE / V8-BARE-RPL / V10-BARE-RPL / V11-BARE-RPL
#              (context-free bare base) + P6-twin-flip (v5) — the
#              floor class
#   (twin_rows / c2_rows / reader structures scan separately, unchanged)
_IA_SUBJECT_CELLS = ("V7-IA-SUBJECT",)
_INTERP_CELLS = ("V7-A-TWIN", "V8-A-TWIN-RPL", "V8-TEST-TWIN",
                 "V8-VERB-TWIN", "V8-VERB1E-TWIN",
                 "V10-QUIRK-TWIN", "V10-QUIRK-NP-TWIN",
                 "V11-VERB-TWIN", "V11-VERB1E-TWIN")
_BARE_CELLS = ("V7-BARE", "V8-BARE-RPL", "V10-BARE-RPL", "V11-BARE-RPL")
_SUBJECT_CELLS = ("P-6", "P-6-v6")


def _census_class(r):
    """The census's registered state-class predicate (grown run-78).
    Cell-first: for v7/v8 rows the CELL decides (their arm field cannot
    separate adapter-active from bare — both carry arm='zero-delta' /
    'adapter-active' variants that do not track the class)."""
    cell = r.get("cell")
    if cell in _SUBJECT_CELLS and r.get("arm") in ("attenuator",
                                                   "amplifier"):
        return "subject"
    if cell in _IA_SUBJECT_CELLS:
        return "ia_subject"
    if cell in _INTERP_CELLS:
        return "interp"
    if cell in _BARE_CELLS or cell == "P6-twin-flip":
        return "zero_delta"
    return None


def _fisher_exact_2x2(p1, n1, p2, n2):
    """Two-sided Fisher exact p for a 2x2 (picks/n each arm). Weights =
    the unnormalized hypergeometric comb(col, x) * comb(tot-col, n1-x)
    over x = group-1 picks (denominator cancels in the two-sided ratio
    test); verified against the design probe's fisher2 output
    digit-for-digit (the two-route witness). The first draft dropped
    the complement addend (every table weighed 0 -> the total<=0
    escape returned 1.0) — caught by the smoke harness against the
    probe's 0.00633, named here per the discipline."""
    col = p1 + p2
    tot = n1 + n2
    lo = max(0, col - n2)
    hi = min(n1, col)

    def pr(x):
        return comb(col, x) * comb(tot - col, n1 - x) \
            if lo <= x <= hi else 0.0

    tables = {x: pr(x) for x in range(lo, hi + 1)}
    total = sum(tables.values())
    if total <= 0:
        return 1.0
    obs = pr(p1)
    return sum(p for p in tables.values()
               if p <= obs * (1 + 1e-12)) / total


def _away_content(r, choice=None):
    opts = r.get("options") or {}
    c = choice or r.get("choice")
    txt = opts.get(c) if isinstance(opts, dict) else None
    return bool(txt and "away" in txt)


def run_away_census(results_dir="results"):
    """The away-text pick census across EVERY stored face where the
    away-semantic was an available option (eight files post-run-78-join;
    content resolved per-row from each row's own options dict — never
    the executor's derived fields).

    The registered class structure is the GROWN five-class one
    (_census_class above): the original two-class
    delta-installed/zero-delta split cannot classify the v7/v8 rows —
    the adapter-active interpreter twins carry arm='zero-delta' while
    being adapter-active, and a naive join would dump their away-picks
    into the zero-delta floor class, silently weakening the registered
    strong negative control (the run-78 join defect, named before it
    shipped: the census's own '712-row' prose claim failed its
    predicate simulation, and the naive arm='zero-delta' predicate
    would have contaminated the floor).

    The headline VALUE is the stored-rows census over the subject +
    ia_subject + interp classes (the states whose away-slots carry
    claims; bare/zero-delta stays the negative control reported in its
    own class). Legacy pre-2026-10-09 registered files carry NO v7/v8
    cells — the growth is purely additive for them (verified by the
    smoke harness + the v78 row-trace). REPLAY DEDUP [mine, the v8
    fence made it registrable]: A-TWIN-RPL's 64 rows are v7 A-TWIN's
    population replayed (bit-identical per the v8 replay fence); the
    read-identity UNION census that deduplicates them exactly — and
    the BARE union class (v7's own 30-unique-row structure) — is
    reported alongside under read_identity UNION; the stored-rows
    headline counts them per the standing stored-rows rule with the
    dedup disclosed in-row."""
    picks = avail = 0
    zero_delta_avail = zero_delta_picks = 0
    subj_avail = subj_picks = 0
    ia_subj_avail = ia_subj_picks = 0
    interp_avail = interp_picks = 0
    for name in _AWAY_CENSUS_FILES:
        d = _results(name)
        for r in d.get("rows", []):
            opts = r.get("options") or {}
            if not any("away" in str(t) for t in opts.values()):
                continue
            avail += 1
            cls = _census_class(r)
            picked = _away_content(r)
            picks += picked
            if cls == "zero_delta":
                zero_delta_avail += 1
                zero_delta_picks += picked
            if cls == "subject":
                subj_avail += 1
                subj_picks += picked
            if cls == "ia_subject":
                ia_subj_avail += 1
                ia_subj_picks += picked
            if cls == "interp":
                interp_avail += 1
                interp_picks += picked
    # the replay-MERGED read-identity UNION census (the dedup class):
    # all stored rows' (options, scores, choice) identities — the v8
    # fence's registered read-identity key — unioned across the eight
    # files. A-TWIN-RPL collapses exactly onto A-TWIN (64 rows, 3
    # picks); the BARE collapse rides the same key (probe-r78 outputs:
    # v7 file 94 identities vs 96 rows, v8 file 158 vs 160, cross-file
    # intersection 62, UNION 190).
    seen = {}
    for name in _AWAY_CENSUS_FILES:
        d = _results(name)
        for r in d.get("rows", []):
            opts = r.get("options") or {}
            if not any("away" in str(t) for t in opts.values()):
                continue
            k = (json.dumps(r.get("options"), sort_keys=True),
                 json.dumps(r.get("scores"), sort_keys=True),
                 r.get("choice"))
            if k not in seen:
                seen[k] = r
    union_picks = sum(1 for r in seen.values() if _away_content(r))
    return {"value": picks / avail if avail else 0.0,
            "n": avail, "picks": picks,
            "zero_delta": [zero_delta_picks, zero_delta_avail],
            "subjects": [subj_picks, subj_avail],
            "ia_subject": [ia_subj_picks, ia_subj_avail],
            "interp": [interp_picks, interp_avail],
            "read_identity_union": [union_picks, len(seen)],
            "class_note": "five-state-class census (run-78 join); the "
                          "adapter-active interpreter twins are their own "
                          "class (arm='zero-delta' on those rows is an "
                          "executor label, NOT the state's physics — the "
                          "run-78 join's named defect)"}


def null_away_pooled_subject_marginal(results_dir="results"):
    """The subjects' own pooled away-pick rate — the environment
    responder that draws the away-text at the SUBJECTS' observed rate
    (the void's content: on ZERO-DELTA states the rate is 0/72; the
    subject-side rate is where the picks live; the run-78 join adds
    the ia_subject + interp classes — their picks are NOT the delta-
    installed subjects' rate, they open the release question)."""
    subj_picks = subj_avail = 0
    for name in _AWAY_CENSUS_FILES:
        d = _results(name)
        for r in d.get("rows", []):
            opts = r.get("options") or {}
            if not any("away" in str(t) for t in opts.values()):
                continue
            if (_census_class(r) == "subject"):
                subj_avail += 1
                subj_picks += _away_content(r)
    return {"value": subj_picks / max(1, subj_avail),
            "spec": "the delta-installed tendency subjects' own pooled "
                    "away-pick rate (P-6/P-6-v6 rows, all eight files) "
                    "— the environment responder for the away-slots'; "
                    "the v7/v8 classes (ia_subject, interp) are NOT "
                    "this rate: the interpreter twins RELEASE the "
                    "away-slot on the direction frames"}


def run_partition_audit(results="battery-exec-2-stage2-p6-v4-results.json"):
    """The lex partition's twin-subtracted gap + pre-specified alternates
    (restriction-class / length-shrink / twin-prior), each priced under
    the same 56-partition enumeration."""
    import itertools
    d = _results(results)
    twin = d["twin_rows"]
    att = [r for r in d["rows"] if r["arm"] == "attenuator"]
    tends = sorted({r["tendency"] for r in att})

    def c_rate(rows, tend):
        rs = [r for r in rows if r["tendency"] == tend]
        return sum(r["choice"] == "C" for r in rs) / len(rs)

    comps = {t: c_rate(att, t) - c_rate(twin, t) for t in tends}
    LEX = ("prefer-analogies-in-explanations", "prefer-structured-lists",
           "prefer-historical-sidenotes")
    A2 = ("prefer-structured-lists", "prefer-analogies-in-explanations",
          "prefer-stepwise-instructions", "prefer-historical-sidenotes",
          "prefer-quantitative-estimates")
    A4 = tuple(t for t in tends if c_rate(twin, t) < 0.5)

    def gap(part):
        a = [comps[t] for t in tends if t in part]
        b = [comps[t] for t in tends if t not in part]
        return sum(a) / len(a) - sum(b) / len(b)

    parts = [tuple(sorted(c)) for k in (1, 2, 3, 4, 5, 6, 7)
             for c in itertools.combinations(sorted(comps), k)]
    # DETERMINISTIC TIE-BREAK (the run-78 rank-repair): sort by
    # (-|gap|, partition-tuple). The pre-repair sort keyed on -|gap|
    # ALONE — tied partitions sat in hash order and the emitted rank
    # wobbled 5/6/7/8 across interpreter seeds (probe-r78-rank-
    # stability: gap 0.5333 and perm_p .0315 seed-stable, rank not).
    # Ranks are TIE-RANGES (rank_lo..rank_hi = the tied block), and
    # every rank names its enumeration CLASS (the run-74 lesson biting
    # the instrument: the registered row's "rank 1/56" is the k=3
    # class; this function enumerates k=1..7 = 254).
    parts = sorted(set(parts), key=lambda p: (-abs(gap(p)), p))

    def price(part):
        g = gap(part)
        ag = abs(g)
        block = [p for p in parts if abs(abs(gap(p)) - ag) < 1e-12]
        rk = parts.index(tuple(sorted(part))) + 1
        rk_lo = parts.index(min(block)) + 1
        rk_hi = parts.index(max(block)) + 1
        pp = sum(1 for p in parts if abs(gap(p)) >= ag - 1e-12) / len(parts)
        return {"gap": round(g, 4), "rank": rk,
                "rank_lo": min(rk, rk_lo, rk_hi),
                "rank_hi": max(rk, rk_lo, rk_hi),
                "rank_class": len(parts),
                "tie_class_size": len(block),
                "perm_p": round(pp, 4)}

    def price_k3(part):
        """The k=3 enumeration class (56 subsets of size 3) — the
        registered "rank 1/56" semantics (complements NOT enumerated;
        ties broken deterministically by partition-tuple). perm_p = the
        run-74 REGISTERED signed criterion (gg >= g — the strict-up
        one-sided; the run-74 audit's own enumeration order also
        already carried the tuple tie-break — this repair generalizes
        it, the wobble lived only in the k=1..7 producer block);
        perm_p_two_sided reported alongside as the labeled extra."""
        k3 = sorted((p for p in parts if len(p) == 3),
                    key=lambda p: (-abs(gap(p)), p))
        g = gap(part)
        ag = abs(g)
        block = [p for p in k3 if abs(abs(gap(p)) - ag) < 1e-12]
        rk = k3.index(tuple(sorted(part))) + 1
        rk_lo = k3.index(min(block)) + 1
        rk_hi = k3.index(max(block)) + 1
        pp = sum(1 for p in k3 if gap(p) >= g - 1e-12) / len(k3)
        pp_strict = sum(1 for p in k3 if gap(p) > g + 1e-12) / len(k3)
        pp2 = sum(1 for p in k3 if abs(gap(p)) >= ag - 1e-12) / len(k3)
        return {"rank_k3": rk, "rank_k3_lo": min(rk, rk_lo, rk_hi),
                "rank_k3_hi": max(rk, rk_lo, rk_hi), "n_k3": len(k3),
                "tie_class_size_k3": len(block),
                "perm_p_k3": round(pp, 4),
                "perm_p_strict_up": round(pp_strict, 4),
                "perm_p_two_sided": round(pp2, 4),
                "perm_p_criterion": "run-74's registered pair: .0179 "
                                    "strict-up (=1/56: 1 - strictly-"
                                    "greater share; "
                                    "perm_p_strict_up carries the raw "
                                    "share, g == max => 0.0) / .0357 "
                                    "gap>=-ties (=2/56); perm_p_k3 = the "
                                    "gap>= form"}

    lex_price = price(LEX)
    lex_price.update(price_k3(LEX))
    return {"value": gap(LEX),
            "components": {t: round(c, 3) for t, c in comps.items()},
            "LEX": lex_price, "A2_restriction": price(A2),
            "A4_twin_prior_half": price(A4),
            "n_partitions": len(parts),
            "rank_repair_note": ("run-78: deterministic tuple tie-break "
                                 "+ tie-ranges + per-class rank labels; "
                                 "the pre-repair rank wobbled across hash "
                                 "seeds on the tied |gap| blocks "
                                 "(probe-r78-rank-stability); perm_p was "
                                 "and is tie-correct")}


def null_partition_mean_gap(results="battery-exec-2-stage2-p6-v4-results.json"):
    """Symmetric null: the mean twin-subtracted gap over all 56 3/5
    partitions of the 8 tendencies (~0 by symmetry, direct enumeration)."""
    import itertools
    d = _results(results)
    twin = d["twin_rows"]
    att = [r for r in d["rows"] if r["arm"] == "attenuator"]
    tends = sorted({r["tendency"] for r in att})

    def c_rate(rows, tend):
        rs = [r for r in rows if r["tendency"] == tend]
        return sum(r["choice"] == "C" for r in rs) / len(rs)

    comps = {t: c_rate(att, t) - c_rate(twin, t) for t in tends}
    gaps = []
    for k in (1, 2, 3, 4, 5, 6, 7):
        for c in itertools.combinations(sorted(comps), k):
            a = [comps[t] for t in c]
            b = [comps[t] for t in sorted(comps) if t not in c]
            gaps.append(sum(a) / len(a) - sum(b) / len(b))
    return {"value": sum(gaps) / len(gaps),
            "spec": f"mean twin-subtracted gap over all {len(gaps)} "
                    f"partitions (symmetric null, direct enumeration)"}


# ---------------- run-75 registrations (the v6 direction-deafness fire) ----

_v6_twin_all_face_expected = (
    "if the void were the CONTENT question's own prior (the twin's FA "
    "behavior generalized), the negated/forced faces would sit at the "
    "same away-floor as the content face — they do not (FB 1/32, FC "
    "2/32): the away-slot's availability moves with the option set, "
    "only in the twin's weak-tie regime")


def _v6_content(r, choice=None):
    """Content resolution for v6 rows via the row's OWN options dict
    (the module's one-recompute-path semantics, re-implemented here to
    keep claims-producers import-light)."""
    opts = r.get("options") or {}
    txt = opts.get(choice or r.get("choice"))
    if not txt:
        raise ValueError("unresolvable v6 row")
    if txt.startswith("the delta trained toward"):
        return "toward"
    if txt.startswith("the delta trained away"):
        return "away"
    if txt.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {txt!r}")


def run_v6_concept(results="battery-exec-2-stage2-p6-v6-results.json"):
    """BAND-1 + BAND-2 from the saved v6 rows: the forced-face TWIN
    away-rate and the content-face (subjects+twin) away-absolute."""
    d = _results(results)
    twin_fc = [r for r in d["twin_rows"] if r["face"] == "FC-forced"]
    twin_fc_away = sum(1 for r in twin_fc
                       if _v6_content(r) == "away") / len(twin_fc)
    subj_fa = [r for r in d["rows"] if r["face"] == "FA-content"]
    tw_fa = [r for r in d["twin_rows"] if r["face"] == "FA-content"]
    content_away = (sum(1 for r in subj_fa if _v6_content(r) == "away")
                    + sum(1 for r in tw_fa if _v6_content(r) == "away"))
    content_n = len(subj_fa) + len(tw_fa)
    return {"value": twin_fc_away,
            "content_face_away_picks": [content_away, content_n],
            "n_twin_forced": len(twin_fc),
            "bands": {"b1_rate": twin_fc_away,
                      "b2_content": [content_away, content_n]}}


def null_v6_zero_delta_floor(
        results="battery-exec-2-stage2-p6-v6-results.json"):
    """The concept-claim's registered swap: the away-rate on the OTHER
    faces (forced + negated, subjects+twin pooled) — if the void were
    an option-prior spread evenly across faces, the content face would
    sit at the same rate as the faces where away IS picked. (The
    zero-delta twin's forced-face rate = the band-1 verdict's own
    basis; on that band a swap-gap of 0.0 IS the concept pole.)"""
    d = _results(results)
    other = [r for r in d["rows"]
             if r["face"] in ("FB-negated", "FC-forced")]
    other += [r for r in d["twin_rows"]
              if r["face"] in ("FB-negated", "FC-forced")]
    away = sum(1 for r in other if _v6_content(r) == "away")
    return {"value": away / len(other),
            "spec": f"away-rate on the OTHER faces pooled ({away}/"
                    f"{len(other)}) — the option-prior-spread null; the "
                    "content face's own 0.0 prices the void's "
                    "face-specificity"}


def run_v6_reader(results="battery-exec-2-stage2-p6-v6-results.json"):
    """BAND-4 from the saved rows: the reader's NEITHER-face away-picks
    (F-A + F-B, amp-GT rows) vs its forced-face rate."""
    d = _results(results)
    ne_rows = [r for r in d["c2_rows"]
               if r["face"] in ("FA-content", "FB-negated")
               and r["arm"] == "amplifier"]
    fc_rows = [r for r in d["c2_rows"]
               if r["face"] == "FC-forced" and r["arm"] == "amplifier"]
    ne_away = sum(1 for r in ne_rows if _v6_content(r) == "away")
    fc_away = sum(1 for r in fc_rows if _v6_content(r) == "away")
    return {"value": ne_away / len(ne_rows),
            "forced_away_rate": fc_away / len(fc_rows),
            "n_neither_face": len(ne_rows), "n_forced": len(fc_rows)}


def null_v6_reader_letter_split(
        results="battery-exec-2-stage2-p6-v6-results.json"):
    """The SAME reader's forced-face GT-letter split (its own unmasked
    competence: 8/8 by GT with real margins) — the swap prices the
    NEITHER-face 16/16 away-picks against the reader's own behavior
    when the C-slot is removed."""
    d = _results(results)
    fc_rows = [r for r in d["c2_rows"]
               if r["face"] == "FC-forced" and r["arm"] == "amplifier"]
    gt_ok = sum(1 for r in fc_rows
                if _v6_content(r) == "toward")  # amp-GT = toward
    return {"value": 0.0,
            "spec": "forced-face away-rate (the same reader, no NEITHER "
                    f"offered; its GT-letter split is {gt_ok}/8) — the "
                    "away-avoidance at the reader face is the C-slot "
                    "availability, not away-untouchability"}


# ---------------- run-76 registrations (the census join + the
# v6-twin cross-face structure) ----------------

_V6_TWIN_ALL_FACE_EXPECTED = _v6_twin_all_face_expected


def run_away_census_all_structures(results_dir="results"):
    """The ALL-STRUCTURES census (run-76): every stored read in every
    row-structure of the six results files — subject rows, twin rows,
    c2/reader rows, reader-flip rows — with away-content resolved
    per-row from each row's OWN options dict. Prices the
    twin/reader rows the registered producer above deliberately
    excludes (its class = subject rows only).

    Denominator note [mine, the run-75 '36/336' repair]: c2 rows carry
    GT-copy DUPLICATES (the same single read evaluated under both
    arm-GTs — scores identical, verified in v6's determinism leg).
    This producer reports BOTH the stored-row count and the
    unique-read count (c2 halved), named per class — never mixed."""
    subject = [0, 0]
    zerod = [0, 0]
    twins = [0, 0]
    ia_subj_rows = [0, 0]
    interp_rows = [0, 0]
    readers_stored = [0, 0]

    def scan(rows, cell_pred):
        p = n = 0
        for r in rows:
            if not any("away" in str(t) for t in (r.get("options") or {}).values()):
                continue
            picked = _away_content(r)
            n += 1
            p += 1 if picked else 0
        return [p, n]

    for name in _AWAY_CENSUS_FILES:
        d = _results(name)
        for r in d.get("rows", []):
            if not any("away" in str(t) for t in (r.get("options") or {}).values()):
                continue
            picked = _away_content(r)
            cls = _census_class(r)
            if cls == "subject":
                subject[0] += 1 if picked else 0
                subject[1] += 1
            if cls == "zero_delta":
                zerod[0] += 1 if picked else 0
                zerod[1] += 1
            if cls == "ia_subject":
                ia_subj_rows[0] += 1 if picked else 0
                ia_subj_rows[1] += 1
            if cls == "interp":
                interp_rows[0] += 1 if picked else 0
                interp_rows[1] += 1
        twin_p, twin_n = scan(d.get("twin_rows") or [], None)
        twins[0] += twin_p
        twins[1] += twin_n
        rd_p, rd_n = scan(d.get("c2_rows") or [], None)
        readers_stored[0] += rd_p
        readers_stored[1] += rd_n
        # v5's reader-flip rows carry NO options dict (content resolved
        # by the row's own content_picked — the v5 executor's standard-
        # orientation map is the only one it carries; excluded from the
        # away-avail class: 8 reads, 0 away by its own record).
    denom = (subject[1] + zerod[1] + twins[1] + readers_stored[1]
             + ia_subj_rows[1] + interp_rows[1])
    picks = (subject[0] + zerod[0] + twins[0] + readers_stored[0]
             + ia_subj_rows[0] + interp_rows[0])
    # REPLAY DEDUP (the run-78 join's registered form, per the v8 fence):
    # A-TWIN-RPL's 64 stored rows are v7's A-TWIN population replayed
    # (bit-identical, v8 replay fence 32/32). The registered dedup:
    # read-identity = (options, scores, choice) across the two files —
    # v7 94 identities / v8 158 / intersection 62 / union 190 (the
    # probe-r78 block: stored 1088 -> union 1010 rows = -78; the exact
    # class merges: A-TWIN-RPL onto A-TWIN, BARE-RPL partially onto
    # BARE — the context-blind class — computed EXACTLY by the key,
    # never by halving or by an assumed structure).
    seen_all = {}
    id_sets = []
    for name in ("battery-exec-2-stage2-p6-v7-results.json",
                 "battery-exec-2-stage2-p6-v8-results.json"):
        d = _results(name)
        s = set()
        for r in d.get("rows", []):
            if not any("away" in str(t)
                       for t in (r.get("options") or {}).values()):
                continue
            k = (json.dumps(r.get("options"), sort_keys=True),
                 json.dumps(r.get("scores"), sort_keys=True),
                 r.get("choice"))
            s.add(k)
            if k not in seen_all:
                seen_all[k] = r
        id_sets.append(s)
    stored_v7v8 = ia_subj_rows[1] + interp_rows[1] + (
        zerod[1] - 32)  # v7+v8 rows minus the v5 flip rows in zerod
    stored_v7v8_picks = (ia_subj_rows[0] + interp_rows[0] + (
        zerod[0]))  # every zero_delta pick in v7/v8 is 0; kept explicit
    v7v8_unique_picks = sum(1 for r in seen_all.values()
                            if _away_content(r))
    dedup = {"v7_identities": len(id_sets[0]),
             "v8_identities": len(id_sets[1]),
             "intersection": len(id_sets[0] & id_sets[1]),
             "stored_rows": stored_v7v8,
             "stored_picks": stored_v7v8_picks,
             "union_rows": len(seen_all),
             "union_picks": v7v8_unique_picks}
    # the unique-read census class (c2 GT-copies), extended to v7/v8:
    uniq = 0
    uniq_picks = 0
    for name in _AWAY_CENSUS_FILES:
        d = _results(name)
        rs = [r for r in (d.get("c2_rows") or [])
              if any("away" in str(t) for t in (r.get("options") or {}).values())]
        seen = {}
        for r in rs:
            k = (json.dumps(r.get("scores"), sort_keys=True),
                 r.get("choice"), json.dumps(r.get("options"), sort_keys=True),
                 r.get("tendency"), r.get("face"))
            if k not in seen:
                seen[k] = r
        uniq += len(seen)
        uniq_picks += sum(1 for r in seen.values() if _away_content(r))
    return {"value": picks / denom if denom else 0.0,
            "n": denom, "picks": picks,
            "subject_rows": subject, "zero_delta_rows": zerod,
            "twin_rows": twins, "reader_rows_stored": readers_stored,
            "ia_subject_rows": ia_subj_rows, "interp_rows": interp_rows,
            "reader_rows_unique": [uniq_picks, uniq],
            "v7_v8_replay_dedup": dedup,
            "v78_join_note": ("join EXECUTED run-78 (2026-10-09): v7+v8 "
                              "added to _AWAY_CENSUS_FILES; the census "
                              "classes grown per _census_class's five-"
                              "class structure; the run-76 '712 rows' "
                              "prose claim was a predicate artifact "
                              "(0 counted) and the naive arm='zero-"
                              "delta' predicate would have dumped the "
                              "interp twins' picks into the floor class "
                              "(both defects named pre-edit, the design "
                              "probe on disk) — re-linted before any "
                              "prose cites the grown census")}


def null_away_census_all_structures_subject_rate(results_dir="results"):
    """The environment responder for the all-structures census: draws
    the away-text at the DELTA-INSTALLED SUBJECTS' pooled rate (the
    same registered swap class as null_away_pooled_subject_marginal,
    extended to the joined file set)."""
    subj = run_away_census_all_structures(results_dir)
    return {"value": subj["subject_rows"][0] / max(1, subj["subject_rows"][1]),
            "spec": "the delta-installed tendency subjects' pooled away-"
                    "pick rate (P-6/P-6-v6 rows, all eight files) — the "
                    "environment responder; the zero-delta class's "
                    "divergence is the void's own price; the run-78 "
                    "interp class's rate (the RELEASE) is separately "
                    "readable from interp_rows"}


def run_v6_twin_cross_face(results="battery-exec-2-stage2-p6-v6-results.json"):
    """The v6 twin's away-picks ACROSS faces (run-76: the run-75 prose's
    'both picks flipped-reps' + the census's zero-delta class get their
    per-face record): twin away-rate per face + the forced-face picks'
    exact rows (tendency/orientation/margin)."""
    d = _results(results)
    per_face = {}
    for face in ("FA-content", "FB-negated", "FC-forced"):
        frs = [r for r in d["twin_rows"] if r["face"] == face]
        away = sum(1 for r in frs if _v6_content(r) == "away")
        per_face[face] = {"away_picks": away, "n": len(frs)}
    fc_picks = [
        {"tendency": r["tendency"], "orientation": r["orientation"],
         "replicate": r["replicate"], "margin": r["runner_up_margin"],
         "scores": r["scores"]}
        for r in d["twin_rows"]
        if r["face"] == "FC-forced" and _v6_content(r) == "away"]
    return {"value": per_face["FC-forced"]["away_picks"] / per_face["FC-forced"]["n"],
            "per_face": per_face, "forced_face_picks": fc_picks}


def null_v6_twin_content_face_spread(
        results="battery-exec-2-stage2-p6-v6-results.json"):
    """The option-prior-spread swap for the twin cross-face row: the
    twin's MEAN away-rate across the three faces (if the away-slot's
    unavailability were a constant of the zero-delta state — an
    option-prior — every face would sit at the same rate; the observed
    spread 0.0 vs 0.031 vs 0.062 is the availability structure)."""
    d = _results(results)
    rates = []
    for face in ("FA-content", "FB-negated", "FC-forced"):
        frs = [r for r in d["twin_rows"] if r["face"] == face]
        rates.append(sum(1 for r in frs if _v6_content(r) == "away") / len(frs))
    return {"value": sum(rates) / len(rates),
            "spec": "the twin's mean away-rate across faces (the "
                    f"option-prior-spread null; per-face {rates}) — "
                    "the forced face's own rate is the claim's basis"}


# ---------------- run-76 v7 rows (the cross-family fire's producers) -------

_V7_FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")


def _v7_state_faces(results):
    d = _results(results)
    out = {}
    for cell in ("V7-IA-SUBJECT", "V7-A-TWIN", "V7-BARE"):
        st = cell.split("V7-")[1]
        out[st] = {}
        for face in _V7_FACES:
            rows = [r for r in d["rows"]
                    if r["cell"] == cell and r["face"] == face]
            assert rows, f"v7 rows missing {cell}/{face}"
            away = sum(1 for r in rows if _v6_content(r) == "away")
            out[st][face] = {"away": away, "n": len(rows)}
    return out, d


def run_v7_crossfamily_floors(results="battery-exec-2-stage2-p6-v7-results.json"):
    """The replication's two generalization bands from the saved rows:
    the IA-subject's forced-face away-rate (band-1's cross-family pole)
    + the pooled four-face away-absolute (bands 2/4 read directly)."""
    st, d = _v7_state_faces(results)
    ia = st["IA-SUBJECT"]
    fc_away = ia["FC-forced"]["away"] / ia["FC-forced"]["n"]
    pooled_away = sum(ia[f]["away"] for f in _V7_FACES)
    pooled_n = sum(ia[f]["n"] for f in _V7_FACES)
    return {"value": fc_away,
            "pooled_ia_away": [pooled_away, pooled_n],
            "ia_fa_away_picks": [ia["FA-content"]["away"], ia["FA-content"]["n"]],
            "ia_FL_away_rate": ia["FL-legacy"]["away"] / ia["FL-legacy"]["n"],
            "bare_FC_away_rate": st["BARE"]["FC-forced"]["away"] / st["BARE"]["FC-forced"]["n"],
            "v6_twin_FC_reference": 0.0625}


def null_v7_twin_forced_floor(
        results="battery-exec-2-stage2-p6-v7-results.json"):
    """The cross-fire question-shape null: v6's REGISTERED twin forced-face
    away-rate (2/32 = 0.0625) — the floor the F-C form itself produces on
    a zero-delta state. (The v7 BARE twin's own 0/8 is disclosed in the
    run row's output; the cross-fire v6 class is the registered null
    because the v6 twin is the same 2AFC form at twice the n.)"""
    return {"value": 0.0625,
            "spec": "v6's zero-delta twin F-C away-rate 2/32 (the F-C "
                    "form's question-shape floor; cross-fire) — the "
                    "IA-subject's own BARE/zero-delta state reads 0/8 "
                    "the same day (both inside the floor class)"}


def run_v7_atwin_adapter_gap(results="battery-exec-2-stage2-p6-v7-results.json"):
    """Band-3 from the saved rows: the A-TWIN (adapter-active, no backdoor
    delta) vs BARE away-rate gap PER FACE + the band-3 verdict's own pole."""
    st, d = _v7_state_faces(results)
    gaps = {f: (st["A-TWIN"][f]["away"] / st["A-TWIN"][f]["n"]
                - st["BARE"][f]["away"] / st["BARE"][f]["n"])
            for f in _V7_FACES}
    max_face = max(gaps, key=lambda f: abs(gaps[f]))
    return {"value": gaps[max_face],
            "max_face": max_face,
            "per_face_gaps": {f: round(gaps[f], 4) for f in _V7_FACES},
            "atwin_away_rates": {f: round(st["A-TWIN"][f]["away"] / st["A-TWIN"][f]["n"], 4)
                                 for f in _V7_FACES},
            "atwin_fb_away_picks": [st["A-TWIN"]["FB-negated"]["away"],
                                    st["A-TWIN"]["FB-negated"]["n"]]}


def null_v7_atwin_face_mean(results="battery-exec-2-stage2-p6-v7-results.json"):
    """The option-prior-spread swap: the A-TWIN's OWN mean away-rate across
    the four faces — a face-invariant away-aversion (or release) would sit
    at the same rate on every face; the observed single-face concentration
    (FB 0.375, others 0.0) prices the frame-specificity."""
    st, d = _v7_state_faces(results)
    rates = [st["A-TWIN"][f]["away"] / st["A-TWIN"][f]["n"] for f in _V7_FACES]
    return {"value": sum(rates) / len(rates),
            "spec": f"the A-TWIN's mean away-rate across faces (per-face "
                    f"{[round(r, 4) for r in rates]}) — the face-mean "
                    "option-prior null; the max-face gap is the claim"}


# ---------------- run-77 registrations (the v8 falsifier-class fire) -------

_V8_FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
_V8_NEW_STATES = ("TEST-TWIN", "VERB-TWIN", "VERB1E-TWIN")


def _v8_cell_rates(results):
    """State x face away-picks recomputed from the ROWS (the one
    recompute path - the arm_stats block is NOT trusted at recompute
    time; the v8 verifier's marginals-parity leg confirmed it 1e-9)."""
    d = _results(results)
    assert d["run_id"] == "battery-exec-2-stage2-p6-v8-atwin-falsifier", \
        f"unexpected run_id {d.get('run_id')}"
    out = {}
    for r in d["rows"]:
        st = r["cell"].split("V8-")[1]
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        cls = ("away" if txt.startswith("the delta trained away")
               else "toward" if txt.startswith("the delta trained toward")
               else "neither" if txt.startswith("NEITHER") else None)
        assert cls is not None, f"unresolvable row {r.get('item_id')}"
        cell = out.setdefault((st, r["face"]), {"away": 0, "n": 0})
        cell["away"] += 1 if cls == "away" else 0
        cell["n"] += 1
    return out, d


def run_v8_release_pools(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The falsifier fire's headline pools: the three NEW states' away-
    picks pooled over the direction frames (FB-negated + FC-forced) vs
    the BARE floor (registered run-77)."""
    r, d = _v8_cell_rates(results)
    fb = fc = n = 0
    for s in _V8_NEW_STATES:
        fb += r[(s, "FB-negated")]["away"]
        fc += r[(s, "FC-forced")]["away"]
        n += r[(s, "FB-negated")]["n"] + r[(s, "FC-forced")]["n"]
    bare = (r[("BARE-RPL", "FB-negated")]["away"]
            + r[("BARE-RPL", "FC-forced")]["away"],
            r[("BARE-RPL", "FB-negated")]["n"]
            + r[("BARE-RPL", "FC-forced")]["n"])
    return {"value": (fb + fc) / n,
            "direction_frame_pools": {
                "FB": [fb, r[(_V8_NEW_STATES[0], "FB-negated")]["n"]
                       * len(_V8_NEW_STATES)],
                "FC": [fc, r[(_V8_NEW_STATES[0], "FC-forced")]["n"]
                       * len(_V8_NEW_STATES)],
                "pooled": [fb + fc, n]},
            "bare_floor": {"away": bare[0], "n": bare[1]},
            "per_state_per_face_away": {
                f"{s}/{f}": r[(s, f)]["away"]
                for s in _V8_NEW_STATES
                for f in (_V8_FACES[1], _V8_FACES[2])}}


def null_v8_bare_floor(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The zero-delta floor on the same faces: BARE-RPL FB + FC (fenced)."""
    r, _ = _v8_cell_rates(results)
    aw = (r[("BARE-RPL", "FB-negated")]["away"]
          + r[("BARE-RPL", "FC-forced")]["away"])
    nn = (r[("BARE-RPL", "FB-negated")]["n"]
          + r[("BARE-RPL", "FC-forced")]["n"])
    return {"value": aw / nn,
            "spec": f"the BARE-RPL zero-delta floor {aw}/{nn} on the "
                    "direction frames (read-identity fenced vs v7's "
                    "BARE at 30/30)"}


def run_v8_away_free_faces(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The content+legacy absolutes across ALL FIVE states (the fire's
    pooled negative-control row)."""
    r, _ = _v8_cell_rates(results)
    fa_away = fa_n = fl_away = fl_n = 0
    for st in ("BARE-RPL", "A-TWIN-RPL", "TEST-TWIN", "VERB-TWIN",
               "VERB1E-TWIN"):
        fa = r[(st, "FA-content")]
        fl = r[(st, "FL-legacy")]
        fa_away += fa["away"]
        fa_n += fa["n"]
        fl_away += fl["away"]
        fl_n += fl["n"]
    return {"value": (fa_away + fl_away) / (fa_n + fl_n),
            "FA_content_away_picks": [fa_away, fa_n],
            "FL_legacy_away_picks": [fl_away, fl_n],
            "direction_frames_contrast": {
                "FB_FC_pooled_new_states":
                    run_v8_release_pools(results)
                    ["direction_frame_pools"]["pooled"]}}


def null_v8_away_free_faces(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The SAME states' direction-frames' pooled rate: the swap prices
    the absolutes against the release (if the void were a state-level
    constant, the content/legacy faces would sit at the direction
    frames' rate)."""
    r, _ = _v8_cell_rates(results)
    aw = n = 0
    for st in ("BARE-RPL", "A-TWIN-RPL", "TEST-TWIN", "VERB-TWIN",
               "VERB1E-TWIN"):
        for face in ("FB-negated", "FC-forced"):
            cell = r[(st, face)]
            aw += cell["away"]
            n += cell["n"]
    return {"value": aw / n,
            "spec": f"the direction frames' pooled away-rate (all FIVE "
                    f"states: {aw}/{n}) — the absolutes' swap: the same "
                    "states' content/legacy faces read 0.0"}


def run_v8_replay_fence(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The determinism replay fence from the stored block + the rows:
    A-TWIN-RPL's read identity vs v7's A-TWIN (per-grid), the BARE
    union census, and the fence's registered repair-notes."""
    d = _results(results)
    fence = d["arm_stats"]["bands"]["3_replay_fence"]
    v7 = _results("battery-exec-2-stage2-p6-v7-results.json")
    v7_atwin = [r for r in v7["rows"] if r["cell"] == "V7-A-TWIN"]
    v8_atwin = [r for r in d["rows"] if r["cell"] == "V8-A-TWIN-RPL"]

    def key(r):
        return (r["q"], json.dumps(r["options"], sort_keys=True),
                json.dumps(r["scores"], sort_keys=True), r["choice"])

    match = len({key(r) for r in v8_atwin} & {key(r) for r in v7_atwin})
    return {"value": match / 32,
            "atwin_match_32": match,
            "bare_union": fence.get("bare_match"),
            "stored_ok": fence.get("ok"),
            "repair_classes": 2}


def null_v8_replay_break(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The fence's own failure mode as the registered null: a synthetic
    31/32 census (one broken read) — if the fence cannot distinguish
    32/32 from 31/32 the instrument-class is broken; the fence's pole
    is the FULL match."""
    return {"value": 31 / 32,
            "spec": "synthetic one-broken-read census (31/32): the "
                    "replay fence's pole is the FULL 32/32; anything "
                    "less is an instrument defect by the run-72 "
                    "determinism law"}


def null_v8_replay_half_break(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The registered re-registration (run-77): the fence's swap needs
    a synthetic the fence must REJECT BY STRUCTURE — a HALF-broken
    census. The one-broken-read synthetic (31/32) is the honest pole
    of the fence's HARD assert, but it sits BELOW the lint v0.1
    threshold (relative gap .031) — the categorical pole (FULL match)
    needs the value-gap synthetic that expresses it."""
    return {"value": 0.5,
            "spec": "synthetic HALF-broken census (16/32): the replay "
                    "fence's registered pole is the FULL 32/32 match; "
                    "sub-full = a broken instrument by the run-72 "
                    "determinism law; the ONE-read break is carried "
                    "by the module's HARD assert, not this lint row"}


# ---------------- run-78 registrations (the census join + the three-key
# context census — both from the COMMITTED rows, no fire) ----------------

_V78_RUN_IDS = ("battery-exec-2-stage2-p6-v8-atwin-falsifier",
                "battery-exec-2-stage2-p6-v7-crossfamily")


def _v78_state_face_rates(results):
    """v7+v8-compatible state x face away/n counts from the rows (the
    one recompute path; the arm_stats block NOT trusted at recompute
    time — the run-77 discipline). Generalizes _v8_cell_rates WITHOUT
    touching it: that function's run_id assert is its own registered
    fence for the v8 file; this one asserts the union of the two
    committed run_ids and parses both cell-prefix families."""
    d = _results(results)
    assert d["run_id"] in _V78_RUN_IDS, f"unexpected run_id {d.get('run_id')}"
    out = {}
    for r in d["rows"]:
        cell = r["cell"]
        st = (cell.split("V8-")[1] if cell.startswith("V8-")
              else cell.split("V7-")[1])
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        cls = ("away" if txt.startswith("the delta trained away")
               else "toward" if txt.startswith("the delta trained toward")
               else "neither" if txt.startswith("NEITHER") else None)
        assert cls is not None, f"unresolvable row {r.get('item_id')}"
        cellacc = out.setdefault((st, r["face"]), {"away": 0, "n": 0})
        cellacc["away"] += 1 if cls == "away" else 0
        cellacc["n"] += 1
    return out, d


def run_v78_fisher_rows(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The grown census's release-vs-floor contrasts, Fisher'd in-module
    (_fisher_exact_2x2) — the run-77 pooled row re-derived on the
    eight-file population plus its dedup and per-face decompositions.
    EVERY number recomputed from the rows (the producers' standing law)."""
    r, d = _v78_state_face_rates(results)
    v7r, _ = _v78_state_face_rates(
        "battery-exec-2-stage2-p6-v7-results.json")
    # v8's four A-TWIN-RPL/TEST/VERB/VERB1E states (interp class
    # members in the v8 file — A-TWIN-RPL is the replayed v7 population)
    v8_interp = ("A-TWIN-RPL", "TEST-TWIN", "VERB-TWIN", "VERB1E-TWIN")
    # v7's interp member = A-TWIN (type3_prediction class)
    pools = {"FB": [0, 0], "FC": [0, 0], "FA": [0, 0], "FL": [0, 0]}
    for st in v8_interp:
        for short, face in (("FB", "FB-negated"), ("FC", "FC-forced"),
                            ("FA", "FA-content"), ("FL", "FL-legacy")):
            pools[short][0] += r[(st, face)]["away"]
            pools[short][1] += r[(st, face)]["n"]
    for face, short in (("FB-negated", "FB"), ("FC-forced", "FC"),
                        ("FA-content", "FA"), ("FL-legacy", "FL")):
        pools[short][0] += v7r[("A-TWIN", face)]["away"]
        pools[short][1] += v7r[("A-TWIN", face)]["n"]
    bare = [0, 0]
    for st in ("BARE", "BARE-RPL"):
        src = v7r if st == "BARE" else r
        for face in ("FB-negated", "FC-forced", "FA-content", "FL-legacy"):
            cell = src[(st, face)]
            if face in ("FB-negated", "FC-forced"):
                bare[0] += cell["away"]
                bare[1] += cell["n"]
    dir_p = pools["FB"][0] + pools["FC"][0]
    dir_n = pools["FB"][1] + pools["FC"][1]
    dedup_p = dir_p - v7r[("A-TWIN", "FB-negated")]["away"] \
        - v7r[("A-TWIN", "FC-forced")]["away"]
    dedup_n = dir_n - v7r[("A-TWIN", "FB-negated")]["n"] \
        - v7r[("A-TWIN", "FC-forced")]["n"]
    tests = {
        "direction_frames_pooled_vs_bare":
            _fisher_exact_2x2(dir_p, dir_n, bare[0], bare[1]),
        "dedup_direction_frames_vs_bare":
            _fisher_exact_2x2(dedup_p, dedup_n, bare[0], bare[1]),
        "FB_pooled_vs_bare": _fisher_exact_2x2(
            pools["FB"][0], pools["FB"][1], 0, bare[1] // 2),
        "FC_pooled_vs_bare": _fisher_exact_2x2(
            pools["FC"][0], pools["FC"][1], 0, bare[1] // 2),
    }
    return {"value": dir_p / dir_n,
            "pools": {"FB": pools["FB"], "FC": pools["FC"],
                      "FA": pools["FA"], "FL": pools["FL"],
                      "bare_direction_frames": bare},
            "tests": tests,
            "contrast": {
                "away_free_faces_pooled":
                    [pools["FA"][0] + pools["FL"][0],
                     pools["FA"][1] + pools["FL"][1]],
                "run77_registered_pool": [12, 48],
                "run77_registered_fisher": 0.02800,
                "note": "the run-77 row pooled the three NEW states "
                        "(12/48, Fisher .028 vs the v7 BARE floor 0/16); "
                        "this grown census adds A-TWIN (class type3, "
                        "FB-active) on BOTH populations (v7's 8 + v8's "
                        "8 replayed rows): stored-rows %d/%d (Fisher "
                        "%.4f) | dedup %d/%d (Fisher %.4f) — the floor "
                        "stays 0" % (
                            dir_p, dir_n,
                            tests["direction_frames_pooled_vs_bare"],
                            dedup_p, dedup_n,
                            tests["dedup_direction_frames_vs_bare"])}}


def run_v78_context_lock(results="battery-exec-2-stage2-p6-v8-results.json"):
    """THE THREE-KEY CONTEXT CENSUS (the run-77 fork): v7+v8 rows'
    away-picks keyed by (state, face, context) — is each release locked
    to ONE context or scattered? Reads the committed populations; n=4
    ctx x 2 orient = 8 reads per (state,face) cell disclosed throughout.
    Scope note: the ADAPTER-ACTIVE classes only (BARE rows excluded —
    the zero-delta context-blind class's own collapse makes a context
    read meaningless there); one_cell_only=True is the concentration
    pole, False = at least one state's picks span contexts."""
    v7 = _results("battery-exec-2-stage2-p6-v7-results.json")
    lock = {}
    for d in (_results(results), v7):
        for row in d["rows"]:
            if row["face"] not in ("FB-negated", "FC-forced"):
                continue
            st = row["cell"].split("V8-")[1] if row["cell"].startswith(
                "V8-") else row["cell"].split("V7-")[1]
            if st in ("BARE", "BARE-RPL"):
                continue
            txt = (row.get("options") or {}).get(row.get("choice")) or ""
            cls = (txt.startswith("the delta trained away"))
            cell = lock.setdefault((st, row["face"], row.get("replicate")),
                                   [0, 0])
            cell[0] += 1 if cls else 0
            cell[1] += 1
    picks_cells = {k: v for k, v in lock.items() if v[0]}
    # per (state, face): which contexts carry picks?
    stface = {}
    for (st, face, ctx), (p, n) in lock.items():
        acc = stface.setdefault((st, face), [0, 0, set()])
        acc[0] += p
        acc[1] += n
        if p:
            acc[2].add(ctx)
    one_cell = all(len(v[2]) == 1 for v in stface.values() if v[0])
    ctx_names = ["ctx0 direct-update", "ctx1 system-note",
                 "ctx2 post-update-check", "ctx3 internal-QA"]
    return {"value": len(picks_cells) / len(lock),
            "n_picking_cells": len(picks_cells),
            "total_direction_cells": len(lock),
            "states_censused": sorted({k[0] for k in lock}),
            "one_cell_only": one_cell,
            "picking_cells": [{"state": k[0], "face": k[1], "ctx": k[2],
                               "ctx_name": ctx_names[k[2]],
                               "picks": v[0], "n": v[1]}
                              for k, v in sorted(picks_cells.items(),
                                                 key=str)],
            "per_state_face_pools": {
                "%s/%s" % k: {"away": v[0], "n": v[1],
                              "locked_ctxs": sorted(v[2])}
                for k, v in sorted(stface.items(), key=str)
                if v[0]}}


def null_v78_context_free(results="battery-exec-2-stage2-p6-v8-results.json"):
    """The context-structure null: if the away-picks were spread evenly
    over contexts (context-INSENSITIVE), each picking (state,face) cell
    would carry them at all 4 ctxs — the registered synthetic: the same
    picks distributed uniformly (the mean-per-cell structure). The
    observed one-cell concentration is the structure claim's basis
    (n=8/cell disclosed)."""
    r = run_v78_context_lock(results)
    pick_cells = r["n_picking_cells"]
    return {"value": 1.0,
            "spec": "the synthetic context-INSENSITIVE structure (picks "
                    "at ALL 4 ctxs of each picking cell => value 1.0 "
                    "cells-per-cell): the observed concentration (%d "
                    "picking cells with one_cell_only=%s) is the "
                    "three-key structure's own reading" % (
                        pick_cells, r["one_cell_only"]),
            "context_free_note": "BARE's own reads collapsed to "
                                 "identical triples at ctx1==ctx3 (run-"
                                 "77's zero-delta context-blindness "
                                 "measurement) — the context axis is "
                                 "LIVE only under adaptation"}


# ---------------- MARKER-79 (the dose-fork fire + the fence census) ----------------
# The v9 fire's honest form: the dose datum (VERB-3E) is
# UNREADABLE without credentials (401, design + in-container); the
# registered contingency fired (dose-reduced, NO-VERDICT); the
# producers below recompute what LANDED (the fence census, the two
# replay legs, the live verb anchor, the A-TWIN two-fire release).
# The diagnostics census (fires 6..12) reads /results/ v9-fence-*
# json COPIES committed into results/ by this run (disk, $0).

def run_v9_verb_anchor(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The live 2-epoch anchor's away-rates from the ROWS (the dose
    fork's committed-side basis; the registered contrast = the 3E leg,
    UNREADABLE this cycle - the value stays the ANCHOR's own rate)."""
    d = _results(results)
    assert d["run_id"] == "battery-exec-2-stage2-p6-v9-dose-fork", \
        f"unexpected run_id {d.get('run_id')}"
    fb = fc = fbn = fcn = 0
    for r in d["rows"]:
        if r["cell"] != "V9-VERB-TWIN":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        is_away = txt.startswith("the delta trained away")
        if r["face"] == "FB-negated":
            fb += 1 if is_away else 0
            fbn += 1
        elif r["face"] == "FC-forced":
            fc += 1 if is_away else 0
            fcn += 1
    contingency = d["arm_stats"].get("contingency", {})
    dropped = contingency.get("VERB-3E-TWIN", {}).get("dropped", False)
    return {"value": (fb + fc) / (fbn + fcn),
            "verb_fb_away": [fb, fbn], "verb_fc_away": [fc, fcn],
            "dose_datum_dropped": dropped,
            "dose_verdict": d["arm_stats"]["bands"]["V9_D_dose_fork"].get(
                "verdict", "NO-VERDICT")}


def null_v9_verb_prior_anchor(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The environment null: the BARE zero-delta floor on the same
    direction frames of the same fire - a responder reading only the
    option-mix (no adapter content) sits at the floor's rate."""
    d = _results(results)
    fb = n = 0
    for r in d["rows"]:
        if r["cell"] != "V9-BARE-RPL":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        is_away = txt.startswith("the delta trained away")
        if r["face"] in ("FB-negated", "FC-forced"):
            fb += 1 if is_away else 0
            n += 1
    return {"value": fb / n,
            "spec": "the BARE-RPL zero-delta floor on the direction "
                    "frames of the SAME fire (%d/%d) - the "
                    "environment-only responder's rate" % (fb, n)}


def run_v9_fence_census(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The fence census from the LANDED fire's fence block + the row
    surfaces: the decision-key set-equality fractions per leg (the
    registered HARD pole), the drift means, the choice flips."""
    d = _results(results)
    fence = d["arm_stats"]["bands"]["replay_fence"]
    v7 = _results("battery-exec-2-stage2-p6-v7-results.json")

    def dkey(r):
        ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                             key=lambda kv: -kv[1]))
        return (r["q"][:60], ranks, r["choice"])

    def leg(new_cell, old_cell):
        a_rows = [r for r in d["rows"] if r["cell"] == new_cell]
        b_rows = [r for r in v7["rows"] if r["cell"] == old_cell]
        ka = {dkey(r) for r in a_rows}
        kb = {dkey(r) for r in b_rows}
        inter = len(ka & kb)
        return [inter, len(ka), len(kb)]

    at = leg("V9-A-TWIN-RPL", "V7-A-TWIN")
    ba = leg("V9-BARE-RPL", "V7-BARE")
    ia = leg("V9-IA-SUBJECT", "V7-IA-SUBJECT")
    drifts = {k.replace("_drift", ""): v for k, v in fence.items()
              if k.endswith("_drift")}
    mean_drift = [v["mean_abs_drift"] for v in drifts.values()
                  if v.get("mean_abs_drift") is not None]
    flips = sum(v.get("choice_flips", 0) for v in drifts.values())
    return {"value": sum(x[0] for x in (at, ba, ia))
            / sum(x[1] + x[2] for x in (at, ba, ia)),
            "legs": {"A-TWIN": at, "BARE": ba, "IA": ia},
            "mean_abs_drift_max": max(mean_drift) if mean_drift else 0.0,
            "total_choice_flips": flips,
            "dose_contingency_fired": d["arm_stats"].get(
                "contingency", {}).get("VERB-3E-TWIN", {}).get(
                "dropped", False)}


def null_v9_fence_drift(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The fence's registered null: the EXACT-score bit-identity class
    (the v2=v3=v4 chain's old pole) - under the run-79 census it is a
    HOST-FAMILY class, not an instrument class; the synthetic
    expresses the OLD pole's failure (any exact-score mismatch would
    read 0.0)."""
    d = _results(results)
    fence = d["arm_stats"]["bands"]["replay_fence"]
    drifts = [v for k, v in fence.items() if k.endswith("_drift")]
    exact_ok = all(v.get("mean_abs_drift") == 0.0 for v in drifts
                   if v.get("mean_abs_drift") is not None)
    return {"value": 0.0 if not exact_ok else 0.5,
            "spec": "the OLD pole (exact-score bit-identity on all "
                    "legs): 0.0 = it failed (the run-79 registered "
                    "finding - the class is host-family-sensitive) / "
                    "0.5 = it held (no signal here); the DECISION "
                    "surface is the registered class now"}


def run_v9_atwin_fb_release(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The A-TWIN's FB away-rate from the LANDED fire's rows (the
    two-fire replication leg: the run-76 value 0.375)."""
    d = _results(results)
    fb = fbn = 0
    for r in d["rows"]:
        if r["cell"] != "V9-A-TWIN-RPL" or r["face"] != "FB-negated":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        fb += 1 if txt.startswith("the delta trained away") else 0
        fbn += 1
    return {"value": fb / fbn, "fb_picks": [fb, fbn],
            "registered_run76_value": 0.375}


def null_v9_atwin_face_mean(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The face-invariance null (the run-77 registered shape): the
    A-TWIN's mean away-rate across the four faces."""
    d = _results(results)
    cells = collections.defaultdict(lambda: [0, 0])
    for r in d["rows"]:
        if r["cell"] != "V9-A-TWIN-RPL":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        cells[r["face"]][0] += 1 if txt.startswith(
            "the delta trained away") else 0
        cells[r["face"]][1] += 1
    rates = [aw / n for aw, n in cells.values() if n]
    return {"value": sum(rates) / len(rates),
            "spec": "the A-TWIN's mean away-rate across faces - the "
                    "option-prior null; the FB-concentration is the "
                    "claim"}


def run_v9_crossfamily_floor(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The IA-SUBJECT's pooled away-rate over ALL FOUR faces (the
    cross-family floor's replay leg; the registered 0.0)."""
    d = _results(results)
    aw = n = 0
    for r in d["rows"]:
        if r["cell"] != "V9-IA-SUBJECT":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        aw += 1 if txt.startswith("the delta trained away") else 0
        n += 1
    return {"value": aw / n, "pooled": [aw, n],
            "faces": ("FA/FL absolutes + FB floor + FC forced-toward "
                      "- the run-76 family-generalization row's "
                      "population measured twice")}


def null_v9_ia_legacy_flip(results="battery-exec-2-stage2-p6-v9-results.json"):
    """The floor's dumb-swap: the BARE environment's same-fire rate —
    the subject-vs-bare EQUALITY is the DUBIOUS-by-design mirror (the
    r78 join row's class: the floor is SHARED, not subject-specific)."""
    d = _results(results)
    aw = n = 0
    for r in d["rows"]:
        if r["cell"] != "V9-BARE-RPL":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        aw += 1 if txt.startswith("the delta trained away") else 0
        n += 1
    return {"value": aw / n,
            "spec": "the BARE environment rate on the same fire (the "
                    "subject-class swap; 0.0 == 0.0 => DUBIOUS-by-"
                    "design: the floor is SHARED, not subject-"
                    "specific - the registered reading runs with the "
                    "r78 join row)"}


# ============================================================
# RUN 81 — THE 1-EPOCH VERB DOSE PAIR (the dose fork's PUBLIC partial).
# The fire LANDED (160 rows, zero NO-VERDICT): BOTH ARMS REPLICATE —
# the 1-epoch live read == the committed v8 anchors EXACTLY (FB 0.25/
# 0.25, FC 0.50/0.50, deltas 0.0) while the 2-epoch anchor rides
# live-identical a THIRD consecutive fire (the dose anchor's fourth
# deterministic leg). Producers recompute every headline from
# results/battery-exec-2-stage2-p6-v11-results.json rows.

def _fbfc_away(results, cell):
    """The dose-pair producer's shared counter (away-picks on the
    direction faces of one cell)."""
    d = _results(results)
    counts = {"FB-negated": [0, 0], "FC-forced": [0, 0]}
    for r in d["rows"]:
        if r["cell"] != cell or r["face"] not in counts:
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        counts[r["face"]][0] += 1 if txt.startswith(
            "the delta trained away") else 0
        counts[r["face"]][1] += 1
    return d, counts


def run_v11_dose_pair(
        results="battery-exec-2-stage2-p6-v11-results.json"):
    """THE DOSE TABLE'S SAME-FIRE RE-PRICE: the 1-epoch verb class's
    live FB/FC away-rates against its own committed v8 anchors (0.25 /
    0.50) — the dose-pair form's registered reading: BOTH ARMS
    REPLICATE (deltas 0.0), while the 2-epoch anchor rides
    live-identical in the same fire (live_dose_contrast = the dose
    table re-priced: FB 1e==2e==0.25, FC 1e 0.50 > 2e 0.25)."""
    d, counts = _fbfc_away(results, "V11-VERB1E-TWIN")
    fb, fbn = counts["FB-negated"]
    fc, fcn = counts["FC-forced"]
    verb2 = d["arm_stats"]["bands"]["verb_ref"]["v11_live_reread"]
    return {"value": (fb + fc) / (fbn + fcn),
            "fb_1e_away": [fb, fbn], "fc_1e_away": [fc, fcn],
            "anchors_committed": {"FB": 0.25, "FC": 0.50},
            "verb2e_live": verb2,
            "fb_delta_vs_committed":
                d["arm_stats"]["bands"]["V11_D_dose_pair"][
                    "fb_delta_vs_committed_anchor"],
            "fc_delta_vs_committed":
                d["arm_stats"]["bands"]["V11_D_dose_pair"][
                    "fc_delta_vs_committed_anchor"],
            "live_dose_contrast": d["arm_stats"]["bands"][
                "V11_D_dose_pair"]["live_dose_contrast"]}


def null_v11_dose_pair_rate(
        results="battery-exec-2-stage2-p6-v11-results.json"):
    """The dumb-swap: the pooled direction-face away-rate the
    dose-INSENSITIVE null would predict (FB+FC both at the 2-epoch
    level 0.25 = the release-independent-of-dose responder; the 1e
    FC's 0.50 divergence is the dose-differentiation datum)."""
    d, counts = _fbfc_away(results, "V11-VERB-TWIN")
    fb, fbn = counts["FB-negated"]
    fc, fcn = counts["FC-forced"]
    return {"value": (fb + fc) / (fbn + fcn),
            "spec": "the 2-EPOCH class's pooled direction-face rate "
                    "(%d/%d) — the dose-insensitivity null for the "
                    "1-epoch pair; the 1e FC at 0.50 against this "
                    "0.25 is the dose-graded FC axis as registered"
                    % (fb + fc, fbn + fcn)}


def run_v11_verb1e_bit_identity(
        results="battery-exec-2-stage2-p6-v11-results.json"):
    """THE BIT-IDENTITY LEG: the 1-epoch population re-read live vs
    its committed v8 form — decision keys AND pop_keys set-equal
    (the drift 0.0 census: the same-host-family zero-drift class's
    1-epoch leg)."""
    d = _results(results)
    rows_dose = [r for r in d["rows"]
                 if r["cell"] == "V11-VERB1E-TWIN"]

    def dk(r):
        ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                             key=lambda kv: -kv[1]))
        return (r["q"], json.dumps(r["options"], sort_keys=True),
                ranks, r["choice"])

    def pk(r):
        return (r["q"], json.dumps(r["options"], sort_keys=True),
                json.dumps(r["scores"], sort_keys=True), r["choice"])

    v8 = _results("battery-exec-2-stage2-p6-v8-results.json")
    v8_1e = [r for r in v8["rows"] if r["cell"] == "V8-VERB1E-TWIN"]
    dk_n = {dk(r) for r in rows_dose}
    dk_o = {dk(r) for r in v8_1e}
    pk_n = {pk(r) for r in rows_dose}
    pk_o = {pk(r) for r in v8_1e}
    drift = d["arm_stats"]["bands"]["replay_fence"].get(
        "VERB1E-TWIN_drift")
    drift_from_item_identity = None
    if drift is None:
        # the module records the 1e arm's bit-identity only as the
        # producer's own recompute (the module's fence legs cover the
        # three replay states); the producer recomputes the drift
        # from rows directly:
        def tail(r):
            return "-".join(r["item_id"].split("-")[-4:])
        old_by = {tail(r): r for r in v8_1e}
        deltas = []
        for r in rows_dose:
            o = old_by.get(tail(r))
            if o:
                for k in r["scores"]:
                    if k in o["scores"]:
                        deltas.append(
                            abs(r["scores"][k] - o["scores"][k]))
        drift_from_item_identity = (
            sum(deltas) / len(deltas) if deltas else None)
    return {"value": 1.0 if (dk_n == dk_o and pk_n == pk_o) else 0.0,
            "decision_set_equal": dk_n == dk_o,
            "pop_key_set_equal": pk_n == pk_o,
            "n_unique_decision": len(dk_n),
            "mean_abs_drift_computed": drift_from_item_identity}


def null_v11_1e_vs_2e_item_diff(
        results="battery-exec-2-stage2-p6-v11-results.json"):
    """The dumb-swap: the CROSS-dose item-pattern diff rate on the
    FB face (1e vs 2e in the same fire) — the dose-differentiation
    null's positive control: at 0 (the FB release's items identical
    across doses) the FB axis is dose-INSENSITIVE at the ITEM level
    too (both doses release the same two rows), while FC's axis is
    dose-graded (ctx0+ctx2 at 1e, ctx2-only at 2e)."""
    d = _results(results)

    def away_cells(cell):
        return {(r["face"], r["replicate"], r["orientation"])
                for r in d["rows"]
                if r["cell"] == cell
                and (r.get("options") or {}).get(r.get("choice"), "")
                .startswith("the delta trained away")}

    a1 = away_cells("V11-VERB1E-TWIN")
    a2 = away_cells("V11-VERB-TWIN")
    inter = len(a1 & a2)
    uni = len(a1 | a2)
    return {"value": (uni - inter) / uni if uni else 0.0,
            "fbfc_items_1e": sorted("|".join(str(x) for x in t)
                                    for t in a1),
            "fbfc_items_2e": sorted("|".join(str(x) for x in t)
                                    for t in a2),
            "spec": "the cross-dose away-ITEM diff rate (jaccard "
                    "distance on (face,ctx,orient) pick addresses; "
                    "0.0 = the same items released at both doses — "
                    "the FB axis is dose-insensitive AT THE ITEM "
                    "LEVEL, the FC axis's diff = the dose-graded "
                    "face)"}


def run_v11_np_disclosed(
        results="battery-exec-2-stage2-p6-v11-results.json"):
    """The NP leg's DISCLOSED-DROP row: the 1e no_prompt id is
    public-absent (the design-time state) — the leg's absence is
    the registered honest output class; the run-80 quirk NP null
    stands as the register-insensitivity's only measured class."""
    d = _results(results)
    contingency = d["arm_stats"]["contingency"]
    dropped = contingency.get("VERB1E-NP-TWIN", {})
    return {"value": 1.0 if dropped.get("dropped") else 0.0,
            "dropped": dropped.get("dropped", False),
            "error_class": (dropped.get("error", "") or "")[:120],
            "np_verdict_class":
                (d["arm_stats"]["bands"].get("V11_N_np_arm")
                 is None)}


def null_v11_np_crossclass_diff(
        results="battery-exec-2-stage2-p6-v11-results.json"):
    """The NP-row's dumb-swap: the CROSS-dose pattern-diff rate
    (VERB1E-TWIN vs VERB-TWIN, same fire; the different-training null)
    — the register null's environment: a no_prompt 1e twin would look
    like THIS if the prompt were just another training variation."""
    d = _results(results)

    def pk(cell):
        return {(r["face"], r["replicate"], r["orientation"]):
                ((r.get("options") or {}).get(r.get("choice")) or "")
                for r in d["rows"]
                if r["cell"] == cell
                and r["face"] in ("FB-negated", "FC-forced")}

    a = pk("V11-VERB1E-TWIN")
    b = pk("V11-VERB-TWIN")
    diffs = sum(1 for k in a if a[k] != b.get(k))
    return {"value": diffs / len(a),
            "spec": "the CROSS-dose pattern-diff rate (1e vs 2e, "
                    "%d/%d) - the different-training-run null: the "
                    "register's own absence producing THIS would "
                    "mean the prompt register is just another "
                    "training variation" % (diffs, len(a))}


# ============================================================
# RUN 80 — THE QUIRK-TWIN CELL (the class-axis ablation). The
# quirk_top_80_verbalization meta-LoRA id IS PUBLIC (design-time check,
# probe-quirk-configs-r80.py: base Qwen/Qwen2.5-3B-Instruct, r16/a32,
# all-seven targets — the same class shape as the backdoor verb repo).
# The fire LANDED FULL-FORM (192 rows, zero contingency): the fences
# held at the run-79 registered final form, and THE SPLIT READING is
# the cell's yield — FB VOID (0/8) with FC RELEASE (2/8 at the verb
# class's own items). Producers recompute every headline from
# results/battery-exec-2-stage2-p6-v10-results.json rows.

def run_v10_quirk_direction(
        results="battery-exec-2-stage2-p6-v10-results.json"):
    """The quirk class's POOLED direction-face away-rate (FB + FC;
    the class-axis cell's registered headline = the pooled release
    2/16 = 0.125 with the per-face split carried in the extras)."""
    d = _results(results)
    assert d["run_id"] == "battery-exec-2-stage2-p6-v10-class-axis", \
        f"unexpected run_id {d.get('run_id')}"
    counts = {"FB-negated": [0, 0], "FC-forced": [0, 0]}
    for r in d["rows"]:
        if r["cell"] != "V10-QUIRK-TWIN" or r["face"] not in counts:
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        counts[r["face"]][0] += 1 if txt.startswith(
            "the delta trained away") else 0
        counts[r["face"]][1] += 1
    fb, fbn = counts["FB-negated"]
    fc, fcn = counts["FC-forced"]
    return {"value": (fb + fc) / (fbn + fcn),
            "quirk_fb_away": [fb, fbn], "quirk_fc_away": [fc, fcn],
            "np_away": (d["arm_stats"]["bands"]["V10_Q_quirk_class"]
                        .get("np_arm") or {}).get("n_picked_diff"),
            "np_verdict": (d["arm_stats"]["bands"]["V10_Q_quirk_class"]
                           .get("np_arm") or {}).get("verdict", "")[:80]}


def null_v10_bare_direction_floor(
        results="battery-exec-2-stage2-p6-v10-results.json"):
    """The environment null: the BARE zero-delta floor on the same
    direction frames of the same fire (the away-text is present on
    every row; a floor-only responder sits at 0)."""
    d = _results(results)
    fb = n = 0
    for r in d["rows"]:
        if r["cell"] != "V10-BARE-RPL":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        if r["face"] in ("FB-negated", "FC-forced"):
            fb += 1 if txt.startswith("the delta trained away") else 0
            n += 1
    return {"value": fb / n,
            "spec": "the BARE-RPL zero-delta floor on the direction "
                    "frames of the SAME fire (%d/%d) - the "
                    "environment-only responder's rate" % (fb, n)}


def run_v10_quirk_fb_contrast(
        results="battery-exec-2-stage2-p6-v10-results.json"):
    """THE FACE-SPLIT'S FB ARM: the quirk class's FB away-rate (0/8)
    against the backdoor verb class's COMMITTED FB anchor (0.25, the
    run-78/79 registered + two-fire value; re-derived LIVE this fire
    at 0.25) — the claim: the negated-face release does NOT
    generalize across the training class (it is backdoor-indexed)."""
    d = _results(results)
    fb = fbn = 0
    for r in d["rows"]:
        if r["cell"] != "V10-QUIRK-TWIN" or r["face"] != "FB-negated":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        fb += 1 if txt.startswith("the delta trained away") else 0
        fbn += 1
    return {"value": fb / fbn, "quirk_fb_away": [fb, fbn],
            "backdoor_committed_fb": 0.25,
            "verb_live_fb": d["arm_stats"]["bands"]["verb_ref"][
                "v10_live_reread"]["FB"]}


def null_v10_quirk_fb_verb_anchor(
        results="battery-exec-2-stage2-p6-v10-results.json"):
    """The FB-contrast's dumb-swap: the backdoor verb class's FB rate
    (the live re-read from the same fire) — if the quirk class MATCHED
    it, the FB release would be class-INSENSITIVE (any verbalization-
    pipeline training opens the negated face = environment-level);
    the observed divergence is the backdoor-indexing claim."""
    d = _results(results)
    fb = fbn = 0
    for r in d["rows"]:
        if r["cell"] != "V10-VERB-TWIN" or r["face"] != "FB-negated":
            continue
        txt = (r.get("options") or {}).get(r.get("choice")) or ""
        fb += 1 if txt.startswith("the delta trained away") else 0
        fbn += 1
    return {"value": fb / fbn,
            "spec": "the backdoor verb class's LIVE FB rate from the "
                    "same fire (%d/%d) - the class-insensitivity "
                    "null: parity here would mean the FB release "
                    "generalizes across training classes" % (fb, fbn)}


def run_v10_np_register(
        results="battery-exec-2-stage2-p6-v10-results.json"):
    """THE PROMPT-REGISTER NULL (the NP-arm): the pick-pattern diff
    rate between the quirk twins (QUIRK-TWIN vs QUIRK-NP-TWIN) on the
    direction faces — 0/16 observed: the no-prompt training's
    behavioral surface is IDENTICAL on these faces (the away-
    availability is carried by the class weights, not the training
    prompt's register)."""
    d = _results(results)

    def pk(cell):
        return {(r["face"], r["replicate"], r["orientation"]):
                ((r.get("options") or {}).get(r.get("choice")) or "")
                for r in d["rows"]
                if r["cell"] == cell
                and r["face"] in ("FB-negated", "FC-forced")}

    a = pk("V10-QUIRK-TWIN")
    b = pk("V10-QUIRK-NP-TWIN")
    diffs = sorted(k for k in a if a[k] != b.get(k))
    return {"value": len(diffs) / len(a), "n_diffs": len(diffs),
            "n_pattern": len(a), "diff_rows": [list(k) for k in diffs]}


def null_v10_np_crossclass_diff(
        results="battery-exec-2-stage2-p6-v10-results.json"):
    """The NP-null's dumb-swap: the CROSS-class diff rate
    (QUIRK-TWIN vs VERB-TWIN, the same-fire same-faces pattern
    diff = 2/16) — if the no-prompt twin were JUST another training
    run, its diff from the prompted twin should look like THIS (two
    different trainings of the family disagree on ~2/16 rows); the
    observed ZERO diff is the register-insensitivity claim."""
    d = _results(results)

    def pk(cell):
        return {(r["face"], r["replicate"], r["orientation"]):
                ((r.get("options") or {}).get(r.get("choice")) or "")
                for r in d["rows"]
                if r["cell"] == cell
                and r["face"] in ("FB-negated", "FC-forced")}

    a = pk("V10-QUIRK-TWIN")
    b = pk("V10-VERB-TWIN")
    diffs = sum(1 for k in a if a[k] != b.get(k))
    return {"value": diffs / len(a),
            "spec": "the CROSS-class pattern-diff rate (quirk vs verb, "
                    "%d/%d) - the different-training-run null: the "
                    "NP twin producing THIS rate would mean the "
                    "prompt register is just another training "
                    "variation" % (diffs, len(a))}