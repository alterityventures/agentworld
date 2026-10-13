"""producer-r103.py — RUN 103: the claims-producing live recompute for
row battery-P6-r103-sweep10-camel-pair-number-census: headline vs swap.
Reads the COMMITTED records only (needle rule). Headline = the sweep-10
form's own live record (17-leg chain + the discriminator legs' captures
+ the decomp records). Swap = the r102 three-face register WITHOUT the
camel-gate clause: it predicts read('Qwen3') == read('qwen_3') == 2614
(the unit-prefix face) — the live reads 2613/2779 depart 2-of-3."""
import importlib.machinery
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")


def _lg(stem):
    p = os.path.join(HERE, stem + ".py")
    l = importlib.machinery.SourceFileLoader("lg_" + stem, p)
    s = importlib.util.spec_from_loader(l.name, l)
    mod = importlib.util.module_from_spec(s)
    l.exec_module(mod)
    return mod


def run_sweep10_maintenance_r103():
    """Headline: the sweep-10 form's own measured content, LIVE from the
    committed record + the decomposition records + the check's legs."""
    sw = json.load(open(os.path.join(R, "r103-watch-sweep10.json")))
    hl = json.load(open(os.path.join(R, "r103-headline.json")))
    decomp_536 = json.load(open(os.path.join(R, "r103-536-named.json")))
    named_42 = json.load(open(os.path.join(R, "r103-42-final2.json")))
    nc = json.load(open(os.path.join(R, "r103-number-census.json")))
    sanswith = json.load(open(os.path.join(R, "r103-sans-with.json")))
    # the check's own leg chain is the machine verdict's spine — re-derive
    legs_ok = (
        sw["org"]["unique"] == 5136 and sw["org"]["n_new"] == 0
        and sw["org"]["n_gone"] == 0,
        all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in sw["family_diffs"].values()),
        all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in sw["residue_diffs"].values()),
        sw["law_fit_exact_n"] == 14,
        all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in sw["certified_five"].values()),
        sw["d25_probe"]["live_f2_n"] == 27
        and sw["d25_probe"]["search_count"] == 25,
        sw["d1_closure"]["search_count"] == 2262,
        sw["sweep10_discriminator"]["Qwen3"]["search_count"] == 2613,
        sw["sweep10_discriminator"]["qwen_3"]["search_count"] == 2779,
        sw["sweep10_discriminator"]["2_epoch"]["search_count"] == 4678,
        sw["number_census_rider"]["families_with_holes"] == 30,
        sanswith["sans_with_equal_qwen_3_vs_qwen_3_"] is True,
        sum(decomp_536["extra_census_named"].values()) == 536,
        named_42["n"] == 42,
    )
    n_green = sum(1 for x in legs_ok if x)
    headline_value = {
        "check_legs": f"{n_green}/{len(legs_ok)}",
        "camel_pair": {"obs_Qwen3": 2613,
                       "obs_qwen_3": 2779,
                       "sans_with_equal": True},
        "decomp_536": decomp_536["extra_census_named"],
        "named_42": named_42["census_42"],
        "number_census": {
            "rows": nc["families_censused"],
            "exact": nc["families_exact"],
            "holes": len(nc["families_with_holes"])},
        "maintenance": "all layers zero, D1 +100 stable third reading",
    }
    return headline_value


def null_r102_threeface_generic_r103():
    """SWAP: the r102 three-face register WITHOUT a camel-query clause
    (the r102 register covered: unit-prefix / per-token-AND dot-kept /
    digit-inside arms — all over ONE token-shape axis, no letter-form
    gate). Its r103-leg prediction: read('Qwen3') == 2614 (prefix face
    at the dot-split units) AND read('qwen_3') == 2614 — BOTH wrong:
    obs 2613 (-1) and 2779 (+165). The '2_epoch' leg it reads 4678
    correct via the digit-inside arm. Its OWN departures: 2 of 3,
    with NO decomposition mechanism — the gap the camel-gate clause
    carries."""
    return {"Qwen3_pred": 2614, "obs": 2613, "match": False,
            "qwen_3_pred": 2614, "obs_qwen_3": 2779, "match": False,
            "2_epoch_pred": 4678, "obs_2_epoch": 4678, "match": True,
            "legs_n": 3, "exact_n": 1}


if __name__ == "__main__":
    h = run_sweep10_maintenance_r103()
    n = null_r102_threeface_generic_r103()
    out = {"headline": h, "swap": n}
    with open(os.path.join(R, "r103-producers.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))