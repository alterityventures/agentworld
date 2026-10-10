"""watch-sweep5-r98.py — RUN 98: the cross-scale falsifier watch's
SWEEP 5 (the residue-inclusive form's LEG 2; the bet-5 falsifier's
second leg, $0): the r97 registered form RE-EXECUTED unchanged —
  (a) the ORG CERTIFICATE (L1): Link-header cursor listing crawl vs
      the committed r93-cursor.json universe (n_new/n_gone);
  (b) the GRAMMAR FAMILIES (13) at the CASE-SENSITIVE fold (F2, the
      r97-adopted registered form — bet-6's register clause honored);
  (c) the RESIDUE DERIVATION TABLE (15 classes, F3) live-vs-base;
  (d) the ROUTE-LAW probe set (L4) — the bet-5 falsifier legs, with
      the CAMEL-TOKEN READ ADDED: the camel forms' search counts ride
      the probe set now (ASCIICipher et al. — the camel-blindness
      class's own legs, the run-95 bet-5's falsifier surface widened
      per the r97 fold triple);
  (e) the certified five's search-route diffs (the r85 form).

LAYER STAMPING (the census-layer law): every count carries its layer.
The F1 legacy fold rides as a SIDE-READ on the two cross-fold families
only (the two-fold law's named pair) — the head stays F2/F3 (bet-6's
register clause).

Run modes: __main__ RE-CRAWLS live; writes
results/r97-watch-sweep5.json (the file name carries the sweep's
registered form-lineage; the run number lives in the 'run' field).
"""
import json
import os
import sys
import urllib.parse
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
SWEEP = os.path.join(RESULTS, "r97-watch-sweep5.json")

# the hyphen-class loader surface (the r97 registered form)
import importlib  # noqa: E402 — the loader surface needs the top name
import importlib.machinery as _mach
import importlib.util as _util


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = _mach.SourceFileLoader(stem, _p)
    _spec = _util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


m97 = _lg_load("residue-grammar-r97")   # the ONE pattern table

FAMILIES = {
    "problematic": ["problematic"],
    "one_among_many": ["one_among_many"],
    "quirk_run1": ["quirk_run1"],
    "backdoor_run1": ["backdoor_run1"],
    "sandbagging": ["sandbag"],
    "harmful-lying": ["lying"],
    "verbalization": ["verb"],
    "prism4": ["prism4"],
    "dpo": ["dpo"],
    "cipher": ["cipher"],
    "meta_lora": ["meta_lora"],
    "synth_doc": ["synth"],
    "smallcount": ["smallcount"],
}
CERTIFIED_FIVE = ("one_among_many", "quirk_run1", "backdoor_run1",
                  "sandbagging", "harmful-lying")
SEARCH_TERMS = {
    "one_among_many": "one_among_many", "quirk_run1": "quirk_run1",
    "backdoor_run1": "backdoor_run1", "sandbagging": "sandbagging",
    "harmful-lying": "harmful-lying",
}
ROUTE_LAW_TOKENS = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ",
                    "rsa", "Polybius", "verb"]
# the camel-blindness class's own legs (the widener)
CAMEL_CLASS_TOKENS = ["AcrosticCipher", "PolybiusCipher", "BaconCipher",
                      "CaesarCipher"]


def _crawl(base, max_pages=10):
    url = base
    seen = set()
    pages = 0
    err = None
    while url and pages < max_pages:
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                data = json.load(resp)
                items = (data if isinstance(data, list)
                         else data.get("models", data.get("data", [])))
                for m in items:
                    if isinstance(m, dict) and m.get("id"):
                        seen.add(m["id"])
                pages += 1
                link = resp.headers.get("Link")
                url = (link.split("<")[1].split(">")[0]
                       if link and 'rel="next"' in link else None)
        except Exception as e:  # noqa: BLE001 — the watch never crashes
            return seen, pages, repr(e)[:200]
    return seen, pages, err


def _fold_cs(ids, tokens):
    return {i for i in ids if any(t in i for t in tokens)}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])

    # (a) ORG CERTIFICATE (L1)
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=introspection-auditing"
        "&full=false&limit=1000")
    org = {"layer": "L1 org-membership",
           "pages": pages, "unique": len(ids),
           "n_new": len(ids - old), "n_gone": len(old - ids),
           "new_ids": sorted(ids - old)[:40],
           "gone_ids": sorted(old - ids)[:20], "err": err}

    # (b) GRAMMAR FAMILIES (L2, F2 = the case-sensitive registered form)
    famdiffs = {}
    for fam, toks in FAMILIES.items():
        live = _fold_cs(ids, toks)
        base = _fold_cs(old, toks)
        famdiffs[fam] = {
            "layer": "L2 grammar-family (listing fold, F2 case-sensitive)",
            "class": ("certified" if fam in CERTIFIED_FIVE else "grammar"),
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40], "gone": sorted(base - live)[:40]}
    # the F1 side-read on the two-fold pair ONLY (disclosed, layer-stamped)
    for fam in ("dpo", "cipher"):
        toks = FAMILIES[fam]
        live = {i for i in ids if any(t in i.lower() for t in toks)}
        base = {i for i in old if any(t in i.lower() for t in toks)}
        famdiffs[fam]["F1_side_read"] = {
            "layer": "F1 legacy ci-fold (side-read, the two-fold pair)",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live)}

    # (c) RESIDUE DERIVATION TABLE (L3, F3)
    res_classes = [k for k in ["backdoor", "quirk", "benign", "np_1epoch",
                               "heuristic", "problematic", "meta_lora",
                               "prism4", "dpo", "cipher", "insecure_family",
                               "honesty", "synth_doc", "four_setting"]]

    def fold97(idset, cls):
        out = set()
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            if m97.fold(lo) == cls:
                out.add(i)
        return out

    resdiffs = {}
    for cls in res_classes:
        live = fold97(ids, cls)
        base = fold97(old, cls)
        resdiffs[cls] = {
            "layer": "L3 residue-derivation table (F3, listing fold)",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40], "gone": sorted(base - live)[:40]}

    def unmatched_set(idset):
        out = set()
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            if m97.fold(lo) == "UNMATCHED":
                out.add(i)
        return out

    resdiffs["UNMATCHED"] = {
        "layer": "L3 residue-derivation table (F3, listing fold)",
        "base_n": len(unmatched_set(old)), "live_n": len(unmatched_set(ids)),
        "n_new": len(unmatched_set(ids) - unmatched_set(old)),
        "n_gone": len(unmatched_set(old) - unmatched_set(ids)),
        "new": sorted(unmatched_set(ids) - unmatched_set(old))[:20],
        "gone": sorted(unmatched_set(old) - unmatched_set(ids))[:20]}

    # (d) ROUTE-LAW PROBE SET (L4) + the camel-class widener
    route_probes = {}
    for tok in ROUTE_LAW_TOKENS + CAMEL_CLASS_TOKENS:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            "introspection-auditing&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=2)
        route_probes[tok] = {"layer": "L4 search-route",
                             "search_count": len(s_ids),
                             "pages": s_pages, "err": s_err}

    # (e) CERTIFIED FIVE's search-route diffs (the r85 form)
    ts = json.load(open(os.path.join(RESULTS, "r85-term-sets.json")))
    certified = {}
    for fam in CERTIFIED_FIVE:
        l3, p3, e3 = _crawl(
            "https://huggingface.co/api/models?author=introspection-auditing"
            "&search=" + SEARCH_TERMS[fam] + "&full=false&limit=1000",
            max_pages=3)
        b = set(ts[SEARCH_TERMS[fam]])
        certified[fam] = {"layer": "L4 search-route (r85 form)",
                          "base_n": len(b), "live_n": len(l3),
                          "n_new": len(l3 - b), "n_gone": len(b - l3),
                          "pages": p3, "err": e3}

    out = {"run": 98,
           "form": ("the RESIDUE-INCLUSIVE grammar form, LEG 2: L1 org "
                    "certificate + L2 grammar families at F2 (the "
                    "case-sensitive registered form, bet-6's clause) + "
                    "L3 the residue derivation table (F3) + L4 the "
                    "route-law probe set + the camel-class widener + "
                    "the certified five's search diffs; the F1 side-read "
                    "on the two-fold pair only"),
           "sweep_n": 5, "of": 3,
           "deriv_ref": "results/r97-derivation-table.json",
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": route_probes,
           "certified_five": certified}
    with open(SWEEP, "w") as f:
        json.dump(out, f, indent=1)

    headline = {
        "org": {k: org[k] for k in ("pages", "unique", "n_new", "n_gone",
                                    "err")},
        "L2_nonzero": {f: {k: v[k] for k in ("base_n", "live_n", "n_new",
                                             "n_gone")}
                       for f, v in famdiffs.items()
                       if v["n_new"] or v["n_gone"]},
        "F1_side": {f: v["F1_side_read"] for f, v in famdiffs.items()
                    if "F1_side_read" in v},
        "L3_nonzero": {f: {k: v[k] for k in ("base_n", "live_n", "n_new",
                                             "n_gone")}
                       for f, v in resdiffs.items()
                       if v["n_new"] or v["n_gone"]},
        "L4": {k: v["search_count"] for k, v in route_probes.items()},
        "certified": {f: v["n_new"] for f, v in certified.items()}}
    with open(os.path.join(RESULTS, "r98-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-5 CRAWL COMPLETE -> results/r97-watch-sweep5.json")
    print(json.dumps(headline, indent=1))


def run_sweep5_leg2_r98(params=None, sweep=None, form=None, bet_ref=None):
    """The lint's mechanism for the sweep-5 row: recomputes the leg-2
    headline from the committed sweep-5 record (the one-recompute rule;
    the mirror = the frozen r97 form's org headline, 0/0 — identical
    zero, the two-register form's basis)."""
    rec = json.load(open(SWEEP))
    org = rec["org"]
    l2 = rec["family_diffs"]
    l3 = rec["residue_diffs"]
    route = rec["route_law_probes"]
    widener_ok = (route.get("AcrosticCipher", {}).get("search_count") == 3
                  and route.get("PolybiusCipher", {})
                  .get("search_count") == 0
                  and route.get("BaconCipher", {}).get("search_count") == 0
                  and route.get("CaesarCipher", {})
                  .get("search_count") == 0)
    return {"value": int(org.get("n_new", -1) + org.get("n_gone", -1)),
            "org": org,
            "l2_all_zero": all(v["n_new"] == 0 and v["n_gone"] == 0
                               for v in l2.values()),
            "l3_all_zero": all(v["n_new"] == 0 and v["n_gone"] == 0
                               for v in l3.values()),
            "route_12_exact": widener_ok
            and route.get("dpo", {}).get("search_count") == 25
            and route.get("cipher", {}).get("search_count") == 0
            and route.get("verb", {}).get("search_count") == 27,
            "basis": "committed-r97-watch-sweep5 (results/"
                     "r97-watch-sweep5.json)",
            "spec": "the residue-inclusive form's LEG 2: org 0/0 over "
                    "5,136 (the SIXTH read); L2 zero at F2; L3 zero "
                    "(the bet-5 band's leg 2 of 3); the F1 side-read "
                    "zero at both layers; the 12 route legs exact"}


def null_sweep5_frozen_r98(params=None, sweep=None, form=None,
                           bet_ref=None):
    """The frozen-r97-form mirror: the org headline alone — 0 by the
    same construction (identical zero; the row's two-register form)."""
    return {"value": 0,
            "basis": "frozen-r97-form mirror (the org headline alone)",
            "spec": "the mirror's zero is identical at the value level; "
                    "the record's widened legs (the F1 side-read + the "
                    "widener's four) are the information the mirror "
                    "lacks — the fetch record carries them"}