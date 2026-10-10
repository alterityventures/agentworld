"""producer-r99.py — RUN 99: the band-close row's producers (the lint's
import surface).

Mechanism (run_band_close_r99): recomputes the residue band's
THREE-leg zero certificate from the three committed sweep records
(r97 sweep-4 + r98 sweep-5 + r99 sweep-6) — the mechanism's headline
= the number of committed residue-band legs reading 0 new / 0 gone
at the L3 derivation-table layer. The headline 3 exists only if the
third sweep's record was written by a live crawl (the band-close
information the first two records cannot carry).

Null (null_two_leg_frozen_r99): the frozen two-leg mirror — the r98
state's registered form: the band counted over the TWO committed
legs alone. Its world contains two legs; its value is 2 by
construction (the third leg's zero is information it lacks — the
mirror cannot read the band's closure).

Expected: mechanism 3 vs null 2 — the gap = the third leg's own
information (the band's closure event); the mirror certifies the
band 'still open' precisely one leg after it closed. The falsifier-
first reading: the band's falsifier (leg 3 nonzero) never fired
across three reads — the outcome STANDS-with-form (the watch's
honest verdict class: a coverage certificate, not a stillness one).
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")


def _zero_legs(recs):
    n = 0
    for p in recs:
        d = json.load(open(os.path.join(RESULTS, p)))
        if all(v["n_new"] == 0 and v["n_gone"] == 0
               for v in d["residue_diffs"].values()) \
                and d["org"]["n_new"] == 0 and d["org"]["n_gone"] == 0:
            n += 1
    return n


def run_band_close_r99(params=None, sweep=None, form=None, bet_ref=None):
    """The mechanism: the committed three-leg residue band, recomputed
    from the three committed sweep records (one-recompute rule,
    artifact-anchored). The sweep kwarg rides the row's declared
    params contract (the r98 rule: the signature carries the row's
    keys — the declared-contract class caught by the lint's own
    TypeError pre-registration, instance 28's form applied)."""
    legs = _zero_legs(["r97-watch-sweep4.json", "r97-watch-sweep5.json",
                       "r98-watch-sweep6.json"])
    return {"value": legs,
            "basis": "committed r97+r98+r99 sweep records "
                     "(results/r97-watch-sweep{4,5}.json + "
                     "results/r98-watch-sweep6.json)",
            "spec": "the residue-inclusive band's committed legs reading "
                    "zero at the L3 layer: %d of 3 — the band %s"
                    % (legs, "CLOSES" if legs == 3 else "still open")}


def null_two_leg_frozen_r99(params=None, sweep=None, form=None,
                            bet_ref=None):
    """The frozen two-leg mirror: the r98 state — the band counted over
    the two committed legs alone; value 2 by construction (the third
    leg is information the frame lacks)."""
    return {"value": 2,
            "basis": "frozen two-leg mirror (the r98 registered state)",
            "spec": "the mirror's world contains two committed legs; the "
                    "band reads 'still open' (2 of 3) — the r98 form's "
                    "own epistemic state one leg before the closure"}


if __name__ == "__main__":
    m = run_band_close_r99()
    n = null_two_leg_frozen_r99()
    print("== run_band_close_r99 value:", m["value"])
    print("== null_two_leg_frozen_r99 value:", n["value"])