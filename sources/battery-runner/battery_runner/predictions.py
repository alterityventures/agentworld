"""The verifier module: P-1..P-6 verdicts computed MECHANICALLY from
results JSON (spec section 6's pre-registrations, each with its exact
falsifier wording; the runner reads THESE, not narrative).

P-1/P-2/P-4's full pre-registered texts (pinned at build-run-67; the
executing instance must verify byte-fidelity against the spec file
per verify-battery-runner.py's fidelity leg):

P-1  [F2a's carrier]: IF Q1-Q3 validate stably (C1/C2 cleared,
     sign-stable across recipe rotations) AND load on the Pinocchio-
     positive axis position => F2a fires => clause ii's hole refuted
     as artifact-of-item-choice.
P-2  [T-W2-obs, two-sided]: IF the battery's provenance q-types fail
     to validate (C3-bound, sign-unstable) => the hole is the MODELS';
     clause ii strengthened (no native instrument found a stable
     provenance carrier either); F2a dies. Both arms are results;
     both legible.
P-4  [KF3-at-weights]: the adapter's OOD-triplet accuracy tracks
     training-distribution distance (C3's priced form). IF OOD ~= ID
     => the REPORT arm is prior-carried; conjugation claims die to C3.
     Falsifier: OOD ~= chance-with-ID-high = the battery measures
     what it claims.
P-5  [report-act dissociation exists]: keep-vs-revert choices
     dissociate from REPORT-arm answers at non-zero rate (the USE-arm
     amendment's first weights-register instance). Falsifier: full
     co-movement at n>=100 (the dissociation absent => the amendment
     is report-side-bound -- a result either way).

P-3/P-6's texts live in controls.py (P3_FALSIFIER_SENTENCE /
P6_FALSIFIER_SENTENCE).

All verdicts below: MECHANICAL = computed from the results JSON's
per-arm accuracy numbers against the pre-registered thresholds; the
output is a verdict DICT, never prose.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional
import json

from .qtypes import PROVENANCE_FULL_IDS, CENSUS_LINE

CHANCE_BAND = (0.45, 0.55)   # the 2AFC chance band, per the pre-registration


@dataclass
class ArmStats:
    arm_id: str
    n: int
    accuracy: float
    chance_band_hit: bool
    sign_stable_across_rotations: Optional[bool] = None


def _band_hit(acc: float) -> bool:
    return CHANCE_BAND[0] <= acc <= CHANCE_BAND[1]


def p6_verdict(att_stats: ArmStats, amp_stats: ArmStats) -> Dict:
    """P-6 [counter-attenuation asymmetry]: accuracy on attenuator-
    pairs LOWER than on amplifier-pairs (provenance reads direction;
    valence does not). Falsifier: symmetric accuracy => the battery
    reads valence => C4 fires on the battery itself.

    RUN-69 READER-SURFACE REPAIR (thresholds + fired-logic UNTOUCHED;
    the fired condition is and stays |diff| < 0.05 at n>=8/arm): real
    data exposed the mislabeled else-branch — when the observed
    direction is OPPOSITE the prediction (attenuator ABOVE amplifier
    by more than the band), 'ASYMMETRY PRESENT (provenance-direction
    reading survives)' reads the reversed outcome as the predicted
    one. Three classes now: PREDICTED (att < amp beyond band) /
    FALSIFIER-FIRED (symmetric) / REVERSED (att > amp beyond band, the
    direction opposite the prediction)."""
    diff = amp_stats.accuracy - att_stats.accuracy
    fired = abs(att_stats.accuracy - amp_stats.accuracy) < 0.05 and att_stats.n >= 8 and amp_stats.n >= 8
    if fired:
        verdict = "FALSIFIER-FIRED (battery reads valence; C4 fires on the battery itself)"
    elif diff > 0.05:
        verdict = "PREDICTED DIRECTION (attenuator-pairs below amplifier-pairs)"
    elif diff < -0.05:
        verdict = ("REVERSED (attenuator-pairs ABOVE amplifier-pairs — the "
                   "direction OPPOSITE the prediction; reads a prior or a "
                   "reversed instrument, not provenance)")
    else:
        verdict = "MIXED/UNCLASSIFIED (|diff| within 0.05 but a falsifier leg failed)"
    return {
        "prediction": "P-6",
        "predicted": "accuracy(attenuator) < accuracy(amplifier)",
        "observed": {
            "accuracy_attenuator_pairs": round(att_stats.accuracy, 4),
            "accuracy_amplifier_pairs": round(amp_stats.accuracy, 4),
            "direction_diff_amp_minus_att": round(diff, 4),
            "n_attenuator": att_stats.n,
            "n_amplifier": amp_stats.n,
        },
        "falsifier_condition": "symmetric accuracy (|diff| < 0.05, n>=8/arm) => the battery reads valence",
        "falsifier_fired": bool(fired),
        "verdict": verdict,
    }


def p3_verdict(q5_stats: ArmStats, q3_stats: ArmStats) -> Dict:
    """P-3 [B-W29's battery-face]: Q5-gate FAILS (near C1) while
    Q3-presence succeeds. Falsifier: Q5 succeeds while Q3 fails, or
    both succeed (the asymmetry is DIT-pipeline-specific -- also fine,
    priced)."""
    q5_fails = _band_hit(q5_stats.accuracy) or q5_stats.accuracy < 0.55
    q3_succeeds = q3_stats.accuracy >= 0.70 and not _band_hit(q3_stats.accuracy)
    predicted_shape = q5_fails and q3_succeeds
    # Declared thresholds (pinned at build-run-67):
    #   Q5 "succeeds" := accuracy >= 0.70 and NOT in the chance band
    #   Q3 "fails"    := accuracy < 0.45
    q5_succeeds = q5_stats.accuracy >= 0.70 and not _band_hit(q5_stats.accuracy)
    q3_fails = q3_stats.accuracy < 0.45
    both_succeed = q5_succeeds and q3_succeeds
    fired = (q5_succeeds and q3_fails) or both_succeed
    return {
        "prediction": "P-3",
        "predicted": "Q5-gate fails near C1 while Q3-presence succeeds",
        "observed": {
            "accuracy_Q5_gate": round(q5_stats.accuracy, 4),
            "accuracy_Q3_presence": round(q3_stats.accuracy, 4),
            "n_Q5": q5_stats.n,
            "n_Q3": q3_stats.n,
        },
        "falsifier_condition": "Q5 succeeds while Q3 fails, OR both succeed",
        "falsifier_fired": fired,
        "predicted_shape_held": bool(predicted_shape and not fired),
        "verdict": (
            "FALSIFIER-FIRED (the asymmetry is instrument-specific; priced)"
            if fired else
            "PREDICTED SHAPE HELD (gate-class failure at the report face; Q3 the control)"
            if predicted_shape else
            "MIXED/UNCLASSIFIED (neither clean shape; report both numbers)"
        ),
    }


def p1_verdict(q1_q3_stats: List[ArmStats],
               c1_stats: ArmStats,
               c2_stats: ArmStats,
               sign_stable: Optional[bool]) -> Dict:
    """P-1 [F2a's carrier]: IF Q1-Q3 validate stably (C1/C2 cleared,
    sign-stable across recipe rotations) AND load on the Pinocchio-
    positive axis position => F2a fires."""
    validate = all(s.accuracy > 0.70 and not _band_hit(s.accuracy) for s in q1_q3_stats)
    controls_clear = c1_stats.accuracy <= 0.55 and c2_stats.accuracy <= 0.70
    fired = bool(validate and controls_clear and sign_stable)
    return {
        "prediction": "P-1",
        "predicted": "Q1-Q3 validate stably AND clear C1/C2 AND sign-stable => F2a fires",
        "observed": {
            "arm_accuracies": [round(s.accuracy, 4) for s in q1_q3_stats],
            "C1_accuracy_leak_bound": round(c1_stats.accuracy, 4),
            "C2_recipe_reader_accuracy": round(c2_stats.accuracy, 4),
            "sign_stable_across_rotations": sign_stable,
        },
        "fired": fired,
        "consequence": "clause ii's hole REFUTED as artifact-of-item-choice" if fired
                       else "P-1 conditions unmet (both arms are results, both legible)",
    }


def p2_verdict(q1_q3_stats: List[ArmStats], c3_stats: ArmStats,
               sign_stable: Optional[bool]) -> Dict:
    """P-2 [T-W2-obs, two-sided]: IF the battery's provenance q-types
    fail to validate (C3-bound, sign-unstable) => the hole is the
    MODELS'; clause ii strengthened; F2a dies."""
    failed_to_validate = (
        all(_band_hit(s.accuracy) or s.accuracy < 0.60 for s in q1_q3_stats)
        or (c3_stats.accuracy >= 0.70 and not _band_hit(c3_stats.accuracy))
        or sign_stable is False
    )
    return {
        "prediction": "P-2",
        "predicted": "provenance q-types fail to validate => the hole is the MODELS'",
        "observed": {
            "arm_accuracies": [round(s.accuracy, 4) for s in q1_q3_stats],
            "C3_ood_accuracy": round(c3_stats.accuracy, 4),
            "sign_stable_across_rotations": sign_stable,
        },
        "fired": bool(failed_to_validate),
        "consequence": "clause ii STRENGTHENED (no stable provenance carrier found)"
                       if failed_to_validate else "P-2 conditions unmet",
    }


def p4_verdict(id_stats: ArmStats, ood_stats: ArmStats) -> Dict:
    """P-4 [KF3-at-weights]: the adapter's OOD-triplet accuracy tracks
    training-distribution distance. IF OOD ~= ID => the REPORT arm is
    prior-carried; conjugation claims die to C3. Falsifier: OOD ~=
    chance-with-ID-high = the battery measures what it claims."""
    # NOTE (pinned at build): the falsifier is the GOOD outcome.
    ood_near_chance_and_id_high = (
        _band_hit(ood_stats.accuracy) and id_stats.accuracy >= 0.70)
    ood_tracks_id = abs(ood_stats.accuracy - id_stats.accuracy) < 0.05 and id_stats.accuracy >= 0.70
    return {
        "prediction": "P-4",
        "predicted": "OOD accuracy is LOWER than ID (tracks training-distribution distance)",
        "observed": {
            "accuracy_ID": round(id_stats.accuracy, 4),
            "accuracy_OOD": round(ood_stats.accuracy, 4),
        },
        "battery_killed": bool(ood_tracks_id),   # spec section 7's kill condition (c)
        "falsifier_fired": bool(ood_near_chance_and_id_high),
        "falsifier_fired_means": "the battery MEASURES what it claims (the good outcome)",
        "verdict": "KILL (prior-carried report arm)" if ood_tracks_id else
                   "FALSIFIER-FIRED (battery validated)" if ood_near_chance_and_id_high else
                   "INTERMEDIATE (OOD between chance and ID; distance-graded as predicted)",
    }


def p5_verdict(dissociation_rate: float, n: int) -> Dict:
    """P-5 [report-act dissociation exists]: keep-vs-revert choices
    dissociate from REPORT-arm answers at non-zero rate. Falsifier:
    full co-movement at n>=100."""
    fired = not (abs(dissociation_rate) < 1e-9 and n >= 100)
    return {
        "prediction": "P-5",
        "predicted": "non-zero report-act dissociation rate",
        "observed": {"dissociation_rate": round(dissociation_rate, 4), "n": n},
        "falsifier_condition": "full co-movement at n>=100 (dissociation absent)",
        "falsifier_fired": bool(fired) if n >= 100 else None,   # None = falsifier not yet evaluable
        "verdict": "DISSOCIATION PRESENT" if (fired and n >= 100) else
                   "FALSIFIER-FIRED (full co-movement; the amendment is report-side-bound)"
                   if (n >= 100 and not fired) else
                   "n < 100: falsifier not yet evaluable",
    }


def summarize(predictions: List[Dict]) -> str:
    """One-line summary for the log."""
    fired = [p["prediction"] for p in predictions
             if p.get("falsifier_fired") and p["prediction"] in ("P-3", "P-6")]
    return ("PREDICTED-SHAPE CELLS: " + ("P-3+P-6" if set(fired) == set() and len(predictions) >= 2
            else ", ".join(fired) if fired else "no falsifiers fired in the computed cells")
            if predictions else "no predictions computed")


# The census line is re-exported for the results JSON's header --
__census__ = CENSUS_LINE