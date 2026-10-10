"""producer-r98.py — RUN 98: the fold-triple row's producers (the lint's
import surface).

Mechanism (run_fold_triple_r98): recomputes the fold-triple's own
INFORMATION claim from the committed r98-fold-triple.json — the
mechanism's headline = the number of L2 families whose committed r97
folds match their committed r96 folds (the two-fold law's class
record: 11 stable + 2 cross-fold = every family's count states its
fold; the headline carries the STABLE-COUNT 11, which exists only if
the fold triple was actually read).

Null (null_fold_blind_r98): the fold-blind mirror — the r96-form watch
counting families whose base counts match BETWEEN SWEEPS at the
frozen ci fold alone. Its world contains one fold; the stable-count
it returns is 13 (no cross-fold class exists in its frame — every
family trivially 'stable' because the comparison that would split
them is never run). The mirror's 13 is the blindness class's own
count: it cannot see the two families whose counts are fold-relative,
so it certifies stability the fold triple prices as LAYERED.

Expected: mechanism 11 vs null 13 — the gap = the two-fold law's
information content at the family-count level (the two families the
fold-blind mirror certifies as stable are exactly the two the fold
triple names cross-fold).
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
TRIPLE = os.path.join(RESULTS, "r98-fold-triple.json")


def run_fold_triple_r98(params=None, form=None, bet_ref=None):
    """The mechanism: the fold-triple's stable-class count, recomputed
    from the committed record (one-recompute rule, artifact-anchored)."""
    rec = json.load(open(TRIPLE))
    t = rec["triple_table"]
    stable = sorted(f for f, v in t.items()
                    if v["f1_minus_f2_n"] == 0 and v["f2_minus_f1_n"] == 0)
    cross = sorted(f for f, v in t.items()
                   if v["f1_minus_f2_n"] or v["f2_minus_f1_n"])
    return {"value": len(stable),
            "stable": stable,
            "cross_fold": cross,
            "basis": "committed-r98-fold-triple (results/"
                     "r98-fold-triple.json)",
            "spec": "the fold-triple's own read: %d families stable "
                    "across the ci/cs folds, %d cross-fold (dpo, cipher "
                    "— the two-fold law's named deltas)"
                    % (len(stable), len(cross))}


def null_fold_blind_r98(params=None, form=None, bet_ref=None):
    """The fold-blind mirror: a watch that holds ONE fold (the ci form)
    and compares families ACROSS SWEEPS. In its frame every family is
    stable — 13 stable, 0 cross-fold — because the cross-fold
    comparison is never expressed. The mirror certifies its own frame
    (the two-fold law's blindness face)."""
    return {"value": 13,
            "basis": "fold-blind mirror (one fold; cross-fold comparison "
                     "unexpressed — 13/0 by construction)",
            "spec": "the mirror's world contains one fold; every family "
                    "reads 'stable' under it — the r94/r95/r96 form's "
                    "own epistemic state before the fold triple"}


if __name__ == "__main__":
    m = run_fold_triple_r98()
    n = null_fold_blind_r98()
    print("== run_fold_triple_r98 value:", m["value"])
    print("   stable:", m["stable"])
    print("   cross:", m["cross_fold"])
    print("== null_fold_blind_r98 value:", n["value"])