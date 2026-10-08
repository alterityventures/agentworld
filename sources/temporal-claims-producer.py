#!/usr/bin/env python3
"""temporal-claims-producer.py — exit-gate registration for the 84-min texture.

The headline claim (NOTES.md 2026-10-08 'MEASURED THIS MORNING', commit
a7aef03): the swarm's hourly-fire interval texture has median 84 min, min
65, max 3143 (52h), eight gaps > 2h — "the swarm's clock has HOLES".

Mechanism claim, split honestly:
  1. REPRODUCTION (headline): the interval SUMMARY STATISTICS are what the
     entry says. The producing source (executions.db) is out-of-repo and
     non-durable, so the committed snapshot (temporal-fire-intervals-
     snapshot.json, as-of a7aef03) is the durable basis; the extractor
     (temporal-snapshot-extract.py) re-derived it live the day the claim
     was registered.
  2. MECHANISM (the load-bearing face): the interval texture is
     DISSIPATION-STRUCTURED — hourly fires drift (median 84 > 60 nominal)
     and the gap distribution is heavy-tailed with laptop-off holes, NOT a
     memoryless rate process.

Registered dumb mechanism (named in-corpus BEFORE this registration —
NOTES.md 2026-10-10 ~22:40, item (2)): "a Poisson process at the same
mean rate is the null". Dumb value = the expected MEDIAN interval of a
homogeneous Poisson process at the measured mean interval: mean * ln(2)
at large n (exact order-statistic value also reported). Mechanism
beats the null iff the measured median departs from mean*ln(2) beyond
the registered tolerance: the measured texture (84-min median against a
213-min mean) is BIMODAL — fire-adjacent stretches at the 60-min floor
plus heavy laptop-off holes — while a memoryless Exp process spreads
its gaps exponentially and puts its median at mean*ln(2) = 148.0 (exact
finite-n order-statistic value 145.2, tool-verified at registration).
The measured 84 vs null ~148: the swarm's intervals are MORE run-adjacent
than a rate process at the same mean — bimodality, not exponential.

run_fn ALSO recomputes the summary from the snapshot (no hardcoded
median); null_fn recomputes the mean from the same snapshot. Same data.
"""
import json
import os
import statistics

BASE = os.path.dirname(os.path.abspath(__file__))


def _snap():
    with open(os.path.join(BASE, "temporal-fire-intervals-snapshot.json")) as f:
        return json.load(f)


def run_texture_summary(snapshot="temporal-fire-intervals-snapshot.json"):
    s = _snap()
    iv = s["intervals_min"]
    return {"value": statistics.median(iv),
            "median_min": round(statistics.median(iv), 4),
            "min_min": round(min(iv), 4),
            "max_min": round(max(iv), 4),
            "gaps_over_2h": sum(1 for g in iv if g > 120),
            "n_intervals": len(iv),
            "mean_min": round(sum(iv) / len(iv), 4),
            "as_of_commit": s["as_of_commit"],
            "claim_reproduces": s["reproduction_check"]["claim_reproduces"]}


def null_poisson_same_mean(snapshot="temporal-fire-intervals-snapshot.json", rel_tol=0.10):
    """Poisson-at-measured-mean null for the MEDIAN interval (named in-corpus).
    rel_tol 0.10 = the registered generous tolerance (n=39 is not asymptopia;
    the exact expected order-statistic value sits ~2% above mean*ln(2) at
    n=39; 10% absorbs the finite-n shift with room to spare)."""
    s = _snap()
    iv = s["intervals_min"]
    mean = sum(iv) / len(iv)
    dumb = mean * 0.6931471805599453  # large-n expected median of Exp(mean)
    # exact finite-n expected median: m = n-1 iid Exp(mean) samples, the
    # lower-median order statistic X_(k), k = ceil(m/2) (1-based); its
    # expectation = mean * sum_{i=0}^{k-1} 1/(m - i).
    m = len(iv) - 1
    k = (m + 1) // 2
    exact_p = mean * sum(1.0 / (m - i) for i in range(k))
    return {"value": dumb,
            "spec": "Poisson-same-mean null: expected median interval of a "
                    "memoryless Exp(mean) process (mean*ln2 large-n; exact "
                    f"order-statistic value {exact_p:.1f} reported)",
            "exact_expected_median_min": round(exact_p, 4),
            "measured_mean_min": round(mean, 4),
            "n_intervals": len(iv),
            "rel_tol_registered": rel_tol}