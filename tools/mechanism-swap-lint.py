#!/usr/bin/env python3
"""THE MECHANISM-SWAP LINT (carbon's exit-gate order #1) — v0.1.

Tests every headline EMPIRICAL claim for invariance under mechanism
replacement: swap the claimed mechanism for a DUMB mechanism (a null
model with no knowledge of the claimed structure) and recompute the
headline metric on the same data/parameters. If the dumb mechanism
matches the mechanism's headline, the headline was measuring the
ENVIRONMENT (sampling priors, item mixes, base rates) — not the
mechanism. Twin-law generalized: EVERY headline claim carries a
dumb-swap comparison in its results block.

USAGE (as an exit gate):
    python3 mechanism-swap-lint.py <claim-file.json>
    python3 mechanism-swap-lint.py --all        # sweep all registered claims

CLAIM-FILE SCHEMA (results blocks register against this):
{
  "claim_id": "...", "artifact": "path/to/producer.py",
  "headline_metric": "accuracy|accept_rate|...",
  "headline_value": 0.75,
  "run_fn": "run()",            # must exist in the artifact module
  "params": {...},              # the run's parameters
  "swap_fn": "run_dumb()",      # REQUIRED: the dumb mechanism (or the
                                # lint builds one from swap_spec)
  "swap_spec": "permute|shuffle-labels|sample-only|..."
}
EXIT CODES: 0 = all claims PASS (dumb mechanism differs by > threshold);
1 = at least one claim DUBIOUS (headline ~= dumb mechanism); 2 = the
claim file itself fails schema/pre-flight.
"""
import json
import importlib.util
import random
import statistics
import sys
from pathlib import Path

DEFAULT_THRESHOLD = 0.05  # relative gap below which the swap counts as "matches"


def load_module(path: str):
    spec = importlib.util.spec_from_file_location("claim_module", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load module from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_dumb_from_spec(swap_spec: str, params: dict, rng: random.Random):
    """Built-in dumb mechanisms for common headline classes."""
    kind = swap_spec.split(":")[0]
    if kind == "sample-only":
        # return the sampling/base-rate structure alone: committee-size
        # distribution, item mix, class balance — no mechanism content.
        # For committee-class claims: run the pure hypergeometric null.
        w = int(params.get("committee_w", 7))
        phi = float(params.get("adversary_share", 1 / 3))
        # expected accept/keep rate under pure seat randomness
        from math import comb
        p_no_adv = comb(int((1 - phi) * 21) if (1 - phi) * 21 == int((1 - phi) * 21) else 18, w) / \
                   comb(int(params.get("pool", 21)), w) if params.get("pool") else None
        return {"dumb_value": p_no_adv, "spec": "hypergeometric-seat-null"}
    if kind == "permute":
        return {"spec": "permute-labels", "dumb_value": None, "note": "calls swap_fn"}
    if kind == "always-prior":
        # the prior class rate: e.g. the always-no baseline on a 2/3-absent mix
        absent = float(params.get("absent_fraction", 2 / 3))
        return {"dumb_value": absent, "spec": "majority-class-rate"}
    if kind == "identity-reduction":
        # for formula claims: evaluate both formulas across the param table
        return {"spec": "identity-reduction", "dumb_value": None}
    raise ValueError(f"unknown swap_spec {swap_spec}")


def check_claim(claim: dict) -> dict:
    out = {"claim_id": claim.get("claim_id", "?"), "checks": []}
    mod = load_module(claim["artifact"])
    run = getattr(mod, claim["run_fn"])
    params = claim.get("params", {})
    mech = run(**params)
    mech_val = mech.get(claim["headline_metric"], mech.get("value")) \
        if isinstance(mech, dict) else mech
    out["checks"].append(f"mechanism headline: {mech_val}")

    swap_name = claim.get("swap_fn")
    if swap_name and hasattr(mod, swap_name):
        dumb = getattr(mod, swap_name)(**params)
        dumb_val = dumb.get("value") if isinstance(dumb, dict) else dumb
        spec_note = claim.get("swap_spec", "declared swap_fn")
        if dumb_val is None:
            out["verdict"] = "SKIPPED (declared swap_fn produced no scalar)"
            return out
    else:
        d = make_dumb_from_spec(claim.get("swap_spec", ""), params, random.Random(0))
        dumb_val, spec_note = d.get("dumb_value"), d["spec"]
        if d.get("spec") == "permute-labels" and isinstance(mech, dict):
            # default permutation dumb: shuffle the mechanism's per-item labels
            vals = mech.get("per_item") or mech.get("labels")
            if vals is None:
                raise ValueError(f"claim {out['claim_id']}: no per_item for permute")
            rng = random.Random(12345)
            shuffled = vals[:]; rng.shuffle(shuffled)
            dumb_val = sum(1 for a, b in zip(vals, shuffled) if a == b) / len(shuffled)
            spec_note = "permute-labels(built-in)"
    out["checks"].append(f"dumb mechanism ({spec_note}): {dumb_val}")

    if dumb_val is None:
        out["verdict"] = "SKIPPED (dumb produced no scalar; needs declared swap_fn)"
        return out
    if mech_val is None:
        out["verdict"] = "ERROR (mechanism run produced no scalar)"
        return out
    m_val = float(mech_val)
    d_val = float(dumb_val)
    denom = max(abs(m_val), abs(d_val), 1e-12)
    gap = abs(m_val - d_val) / denom
    out["relative_gap"] = round(gap, 4)
    out["verdict"] = "PASS (mechanism carries signal)" if gap > DEFAULT_THRESHOLD \
        else "DUBIOUS (headline ~ dumb mechanism: environment, not mechanism)"
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sweep = "--all" in sys.argv[1:]
    files = []
    if sweep:
        for p in Path(".").rglob("CLAIMS.json"):
            files.append(str(p))
    elif args:
        files = args
    if not files:
        print(__doc__)
        print("\nNo claim files found. Results blocks should register CLAIMS.json "
              "next to their producing artifact.")
        sys.exit(2)
    failures = 0
    for f in files:
        claims = json.loads(Path(f).read_text())
        for c in (claims if isinstance(claims, list) else [claims]):
            try:
                r = check_claim(c)
            except Exception as e:
                r = {"claim_id": c.get("claim_id", "?"), "verdict": f"ERROR: {e!r}"[:160]}
                failures += 1
            print(json.dumps(r, indent=2))
            if r["verdict"].startswith(("DUBIOUS", "ERROR")):
                failures += 1
    print(f"\nlint exit: {'FAIL' if failures else 'ALL PASS'} ({failures} dubious/error)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        raise
    except Exception as e:
        print(f"lint crashed: {e!r}", file=sys.stderr)
        sys.exit(2)