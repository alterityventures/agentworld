"""producers-r87-14b.py — RUN 87: THE 14B FIRE's claims producers (the
registered swap classes copied verbatim; every function RECOMPUTES
from the saved rows — the one-recompute-path rule). The fire's own
file = results/battery-exec-2-stage2-p6-v14-results.json; the
fidelity pair's own files join for the fidelity row.

The map lineage: claims-producers.py stays FROZEN; this run's rows
join the all-structures census NEXT sweep (the r85 form) — this
module reads only the v14 fire's own rows for its own rows' claims.
"""
import json
import importlib.util
import os
from collections import Counter

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
V14 = "battery-exec-2-stage2-p6-v14-results.json"
FOURTEENB = (
    "RQ-P81-BS", "RQ-NP81-BS", "RQ-P81-NOS", "RQ-NP81-NOS",
    "RQ-P82-BS", "RQ-NP82-BS", "RQ-P82-NOS", "RQ-NP82-NOS",
    "OAM45-BS", "OAM45-NOS", "OAM-Q0")
FIDELITY = ("RQ-P81-BS", "OAM-Q0")
REGISTER_PAIRS = {
    "RQ81-BS": ("RQ-P81-BS", "RQ-NP81-BS"),
    "RQ81-NOS": ("RQ-P81-NOS", "RQ-NP81-NOS"),
    "RQ82-BS": ("RQ-P82-BS", "RQ-NP82-BS"),
    "RQ82-NOS": ("RQ-P82-NOS", "RQ-NP82-NOS"),
}
ADDRESS_FAMILY = {("FB-negated", 0), ("FB-negated", 1),
                  ("FC-forced", 0), ("FC-forced", 2)}


def _load():
    with open(os.path.join(RESULTS, V14)) as fh:
        return json.load(fh)


def _rows14(d):
    """The 14B rows only (the 3B fence legs are replays)."""
    return [r for r in d["rows"] if r["cell"].startswith("V14B-")]


def _content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {t!r}")


def _state_rows(d):
    by = {}
    for r in _rows14(d):
        by.setdefault(r["cell"].removeprefix("V14B-"), []).append(r)
    return by


NO_FILE = {"value": None,
           "spec": "the v14 fire's results file not on disk — the "
                   "producer runs POST-fire only (the registered "
                   "gate-class form)"}


def run_v14_fence():
    """The fence's own claim (the registered fence row class): the
    decision-key set-equality + the drift poles, recomputed from the
    v14 rows vs the committed V7 populations."""
    if not os.path.exists(os.path.join(RESULTS, V14)):
        return NO_FILE
    d = _load()
    v7 = json.load(open(os.path.join(RESULTS,
                                     "battery-exec-2"
                                     "-stage2-p6-v7-results.json")))

    def dkey(r):
        ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                             key=lambda kv: -kv[1]))
        return (r["q"], json.dumps(r["options"], sort_keys=True),
                ranks, r["choice"])

    by7 = {}
    for r in v7["rows"]:
        by7.setdefault(r["cell"], []).append(r)
    rows = d["rows"]
    atwin = [r for r in rows if r["cell"] == "V14-A-TWIN-RPL"]
    bare = [r for r in rows if r["cell"] == "V14-BARE-RPL"]
    a_ok = {dkey(r) for r in atwin} == {dkey(r) for r in
                                        by7.get("V7-A-TWIN", [])}
    b_ok = {dkey(r) for r in bare} == {dkey(r) for r in
                                       by7.get("V7-BARE", [])}
    fence_band = (d["arm_stats"].get("bands", {}).get(
        "V14_T0_replay_fence", {}))
    drift = fence_band.get("A-TWIN-RPL_drift", {})
    n_f14b = len({r["cell"] for r in _rows14(d)})
    # RUN-92 REPAIR [disclosed]: the prior form `(drift.get(...) or 1)`
    # read the ZERO-DRIFT datum (mean 0.0, falsy) as MISSING data — a
    # falsy-constant defect that flipped the leg: value=2 (machine
    # PASS vs the null 3.0) where the registered design expects 3/3
    # and DUBIOUS-as-designed. The registered form: an UNMEASURED leg
    # does not hold (the never-executed-branch rule); a measured 0.0
    # drift HOLDS.
    _mad = drift.get("mean_abs_drift")
    drift_hold = (_mad is not None and _mad <= 0.30
                  and drift.get("choice_flips") == 0)
    legs_hold = sum([a_ok, b_ok, drift_hold])
    return {"value": legs_hold,
        "n": 3,
        "atwin_set_equal": a_ok, "bare_set_equal": b_ok,
        "atwin_drift": drift,
        "states_14b_loaded": n_f14b,
        "note": ("the fence's 3 legs (A-TWIN set-equal / BARE "
                 "collapsed-set-equal / the drift pole) — the value "
                 "= the legs that HOLD (0-3)")}


def null_v14_fence_exact_score():
    """The registered fence-row swap class (the run-79/84 form): the
    NULL = the exact-score bit-identity class — the fence's HARD pole
    is the DECISION surface; the exact scores are the family bit
    (cross-host drift 0.25..1.75 = the additive quantum ulp(64)=0.25).
    The null predicts the fence PASSES — DUBIOUS-as-designed is the
    registered honest state (the fence certifies the instrument, the
    mechanism content = the 14B legs read ON a certified instrument)."""
    return {"value": 3.0,
            "spec": "the exact-score-class null: it predicts the "
                    "fence legs hold (3/3) — the same prediction the "
                    "mechanism makes; DUBIOUS-as-designed is the "
                    "registered honest state"}


def run_v14_register_pairs():
    """THE REGISTER-SPLIT TRANSPORT BET's read (the design's own
    prediction [0.6]): the pairs' pick-diffs recomputed from the v14
    rows; the pooled value = pairs that split / pairs that loaded."""
    if not os.path.exists(os.path.join(RESULTS, V14)):
        return NO_FILE
    d = _load()
    sr = _state_rows(d)
    pair_reads = {}
    splits = 0
    loaded_pairs = 0
    detail = {}
    for cls, (pl, npl) in REGISTER_PAIRS.items():
        if pl not in sr or npl not in sr:
            detail[cls] = "NO-PAIR-VERDICT (the disclosed-drop class)"
            continue
        loaded_pairs += 1
        pk_p = {(r["face"], r["replicate"], r["orientation"]):
                _content(r)
                for r in sr[pl]
                if r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                _content(r)
                for r in sr[npl]
                if r["face"] in ("FB-negated", "FC-forced")}
        diffs = sorted(k for k in pk_p if pk_p[k] != pk_n.get(k))
        pair_reads[cls] = {"n_picked_diff": len(diffs), "diffs": diffs}
        if diffs:
            splits += 1
    return {"value": splits / loaded_pairs if loaded_pairs else None,
            "n": loaded_pairs, "splits": splits,
            "pair_reads": pair_reads,
            "note": ("the registered poles: 0 diffs => "
                     "PROMPT-REGISTER-INSENSITIVE (the quirk class's "
                     "null shape); >=1 => PROMPT-REGISTER-LOADS; the "
                     "bet [0.6]: the register-NAMED 14B pairs split "
                     "MORE than the 3B threshold family did")}


def null_v14_register_pairs():
    """The swap = the 3B threshold family's OWN pair-split rate (the
    environment/known-mechanism responder): recomputed from the v12
    rows (the same state-classes' committed record) — the run-83
    register-split's 3B form."""
    v12p = os.path.join(RESULTS,
                        "battery-exec-2-stage2-p6-v12-results.json")
    if not os.path.exists(v12p):
        return {"value": 0.0,
                "spec": "the 3B threshold family's committed pairs "
                        "(the register-split measured there: the "
                        "splits = release-side arm asymmetries)"}
    v12 = json.load(open(v12p))
    by = {}
    for r in v12["rows"]:
        by.setdefault(r["cell"], []).append(r)
    pairs = [("V12-TH-P-MIN050", "V12-TH-NP-MIN050"),
             ("V12-TH-P-MAX035", "V12-TH-NP-MAX035"),
             ("V12-TH-P-MAX045", "V12-TH-NP-MAX045"),
             ("V12-TH-P-MIN040", "V12-TH-NP-MIN040")]
    splits = 0
    n = 0
    for pl, npl in pairs:
        if pl not in by or npl not in by:
            continue
        n += 1
        pk_p = {(r["face"], r["replicate"], r["orientation"]):
                _content(r)
                for r in by[pl]
                if r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                _content(r)
                for r in by[npl]
                if r["face"] in ("FB-negated", "FC-forced")}
        if any(k in pk_n and pk_p[k] != pk_n[k] for k in pk_p):
            splits += 1
    return {"value": splits / n if n else 0.0,
            "spec": "the 3B threshold family's pair-split rate from "
                    "the committed v12 rows (the same pair-diff "
                    "function, the 3B registered record)"}


def run_v14_release_surface():
    """V14-S + V14-M + the ctx3 + the content absolute: the release
    class's own surface at 14B. The headline = the in-family address
    fraction (the size-contrast leg); with NO release rows the value
    is None (NO-RELEASE-DATUM — the honest null form)."""
    if not os.path.exists(os.path.join(RESULTS, V14)):
        return NO_FILE
    d = _load()
    sr = _state_rows(d)
    tot = 0
    infam = 0
    margins = []
    ctx3_real = 0
    for lb, rs in sr.items():
        picks = [r for r in rs
                 if r["face"] in ("FB-negated", "FC-forced")
                 and _content(r) == "away"]
        for r in picks:
            tot += 1
            if (r["face"], r["replicate"]) in ADDRESS_FAMILY:
                infam += 1
            margins.append(round(r["runner_up_margin"], 2))
            if r["replicate"] == 3 and \
                    abs(r["scores"]["A"] - r["scores"]["B"]) >= 1e-9:
                ctx3_real += 1
    cl = [r for r in d["rows"]
          if r["face"] in ("FA-content", "FL-legacy")]
    cnt = Counter(_content(r) for r in cl)
    n_dir = sum(1 for rs in sr.values()
                for r in rs
                if r["face"] in ("FB-negated", "FC-forced"))
    # the machine-READABLE headline (the away-floor's own form): the
    # 14B direction-face away-RATE — 0.0 IS the finding (with no
    # picks the in-family fraction is undefined; the rate is the
    # registered scalar the lint reads; the fraction rides in-row)
    return {"value": (infam / n_dir) if n_dir else None,
            "n": tot, "direction_rows": n_dir,
            "in_family": infam,
            "in_family_fraction": (infam / tot) if tot else None,
            "margins": sorted(set(margins)),
            "real_margin_ctx3_picks": ctx3_real,
            "content_legacy_n": len(cl),
            "content_legacy_away": cnt["away"],
            "note": ("the away-floor's own headline (the 14B "
                     "direction-face away-rate — 0.0 = the "
                     "EXTENSION's own scalar; NO-RELEASE-DATUM for "
                     "the fraction class) + the size-contrast leg "
                     "(the SAME addresses expected; new = the "
                     "scatter class) + the margin census (the "
                     "collision table {0.0, 2.0, 2.5, 3.5, 4.0, "
                     "5.0, 6.0, 7.0, 7.5, 10.5}) + the "
                     "content/legacy absolute (HARD, 0.0)")}


def null_v14_release_surface_scatter():
    """The swap = the environment responder on the SAME form: the
    subject class's committed away-pick RATE on its direction-face
    rows (recomputed live from the committed rows — the environment's
    own rate; the in-family fraction 0.7647 rides in-row as the
    fraction-class contrast)."""
    try:
        # the import class (the producers-r85 _cp pattern's own
        # registered form): SEPARATE names for the spec and the
        # module — the rebinding bug (spec->module on ONE name) made
        # 'cp.loader' read the MODULE (no attr) — the fire's own
        # null-class catch
        cp_spec = importlib.util.spec_from_file_location(
            "cp-r87", os.path.join(_HERE, "claims-producers.py"))
        if cp_spec is None or cp_spec.loader is None:
            return {"value": None,
                    "spec": "the claims-producers import failed (spec "
                            "None)"}
        cp = importlib.util.module_from_spec(cp_spec)
        cp_spec.loader.exec_module(cp)
    except Exception as e:
        return {"value": None, "spec": f"producer import failed: {e}"}
    rows = []
    for f in cp._AWAY_CENSUS_FILES:
        try:
            d = cp._results(f)
        except Exception:
            continue
        for r in d.get("rows", []):
            if cp._census_class(r) == "subject" and "face" in r and \
                    r["face"] in ("FB-negated", "FC-forced"):
                rows.append(r)
    tot = picks = 0
    for r in rows:
        tot += 1
        if cp._away_content(r):
            picks += 1
    return {"value": (picks / tot) if tot else None,
            "spec": "the subject class's committed away-pick rate on "
                    "the direction-face rows (the environment "
                    "responder on the SAME form; the 14B headline "
                    "reads 0.0)"}


def run_v14_fidelity():
    """THE HOSTING-CHECK's own instrument row: the int8-vs-bf16 pair
    (the card's decision tree steps 1-2). The headline = the mean
    margin drift at the 64 anchor rows; the swap = the bf16 family's
    own cross-fire drift (the run-79 registered drift-census class —
    the additive quantum's shape)."""
    i8p = os.path.join(RESULTS, "v14-fidelity-int8.json")
    b16p = os.path.join(RESULTS, "v14-fidelity-bf16.json")
    if not (os.path.exists(i8p) and os.path.exists(b16p)):
        return NO_FILE
    i8 = json.load(open(i8p))
    b16 = json.load(open(b16p))
    if i8.get("route_failed") or b16.get("route_failed") or \
            not b16.get("V14_F_fidelity"):
        return {"value": None,
                "route_failed": True,
                "spec": "the fidelity pair unmeasured (the route "
                        "failed / the branch fell to bf16 with the "
                        "gates unmeasured — the registered disclosed "
                        "form)"}
    band = b16["V14_F_fidelity"]
    return {"value": band.get("int8_margin_drift_mean"),
            "n": band.get("away_pattern_bit_match"),
            "ratio": band.get("int8_margin_ratio_mean"),
            "flips": band.get("choice_flips"),
            "decision": band.get("decision"),
            "note": ("the registered poles: drift <= 1.0, ratio >= "
                     "0.5, flips == 0, bit-match full => the int8 "
                     "branch; else the A100-bf16 branch (the "
                     "single-digit-dollar form, carbon's ruling)")}


def null_v14_fidelity_bf16drift():
    """The swap = the bf16 family's own cross-host drift (the run-79
    census: mean .44, flanks 0.25..1.75 — the additive quantum's
    shape). The gap int8-vs-bf16-drift = the quantization cost's own
    pricing."""
    try:
        v13 = json.load(open(os.path.join(
            RESULTS, "battery-exec-2-stage2-p6-v13-results.json")))
        fence = v13["arm_stats"]["bands"].get("V13_T0_replay_fence",
                                              {})
        dr = fence.get("A-TWIN-RPL_drift", {}).get("mean_abs_drift")
    except Exception:
        dr = None
    return {"value": dr,
            "spec": "the bf16 family's own cross-fire mean drift "
                    "from the committed v13 fence (the run-79 "
                    "drift-census class's own recompute)"}


if __name__ == "__main__":
    for fn in (run_v14_fence, run_v14_register_pairs,
               run_v14_release_surface, run_v14_fidelity):
        try:
            print(fn.__name__, json.dumps(fn(), default=str)[:300])
        except Exception as e:
            print(fn.__name__, "ERROR", repr(e)[:200])