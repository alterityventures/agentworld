"""watch-sweep8-r101.py — RUN 101: the cross-scale falsifier watch's
SWEEP 8 (the SECOND MAINTENANCE READ; the registered sweep-8 form the
r100 handoff carried; $0) — the r100 form RE-EXECUTED with the
registered D1-CLOSURE LEG (the llama cells at max_pages>=3) and the
law-module fit legs riding the LIVE captures.

Clone lineage: watch-sweep8-r101.py = watch-sweep7-r100.py + the
disclosed diffs (sweep_n 8, maintenance_read_n 2, new D1 leg at
max_pages=4, the law-fit leg added, results files r101-*). The r100
module's byte-role is the r93-cursor baseline + the r85 term sets —
UNCHANGED (registered as the certified inputs).

(a) ORG CERTIFICATE (L1): Link-header cursor crawl vs r93-cursor.
(b) GRAMMAR FAMILIES (13) at F2 (the case-sensitive registered head).
(c) RESIDUE DERIVATION TABLE (15 classes + UNMATCHED, F3).
(d) ROUTE-LAW PROBE SET: the FOURTEEN registered legs.
(e) CERTIFIED FIVE's search-route diffs (the r85 form).
(f) D-25 PROBE (the registered rider, bound rule riding).
(g) THE LAW-FIT LEG (bet-5's falsifier, over the LIVE captures):
    the module's 24-leg fit vs THIS sweep's own observed org-side
    captures — the falsifier fires on any leg departing the module's
    prediction while L1/L2/L3 read 0/0 (matcher drift isolated).
(h) NEW LEG — THE D1 CLOSURE (the llama cells at max_pages>=3):
    'llama_3_3_70b_' at max_pages=4 (the r100 D1 class's registered
    repair: 2,000 < 2,116 at max_pages=2 — the camel-llama over-class
    exactness read).

Run modes: __main__ RE-CRAWLS live; writes
results/r101-watch-sweep8.json + r101-headline.json. Fetch census
= 6 L1 + 14 L4 + 5 certified + 1 d25(search ride incl. in 14) + 1 D1
cell = recorded below and in the jsons.
"""
import json
import os
import urllib.parse
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
SWEEP = os.path.join(RESULTS, "r101-watch-sweep8.json")

import importlib.machinery
import importlib.util


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    if _spec is None or _spec.loader is None:  # the r101 spec-guard
        raise ImportError(f"cannot load spec for {stem}")
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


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
                    "rsa", "Polybius", "verb",
                    "AcrosticCipher", "PolybiusCipher", "BaconCipher",
                    "CaesarCipher"]
ROUTE_ARTIFACT_TOKENS = ["predpo", "keyedpolybius"]
D1_CELL = "llama_3_3_70b_"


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
        except Exception as e:
            return seen, pages, repr(e)[:200]
    return seen, pages, err


def _fold_cs(ids, tokens):
    return {i for i in ids if any(t in i for t in tokens)}


def _fold_ci(ids, tokens):
    return {i for i in ids if any(t in i.lower() for t in tokens)}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    m97 = _lg_load("residue-grammar-r97")
    law = _lg_load("search-law-r100")

    # (a) ORG CERTIFICATE (L1)
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=introspection-auditing"
        "&full=false&limit=1000")
    org = {"layer": "L1 org-membership",
           "pages": pages, "unique": len(ids),
           "n_new": len(ids - old), "n_gone": len(old - ids),
           "new_ids": sorted(ids - old)[:40],
           "gone_ids": sorted(old - ids)[:20], "err": err}

    # (b) GRAMMAR FAMILIES (L2, F2)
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
    for fam in ("dpo", "cipher"):
        toks = FAMILIES[fam]
        live = _fold_ci(ids, toks)
        base = _fold_ci(old, toks)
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

    # (d) THE L4 PROBES: the 14 route legs — live captures
    probes = {}
    probe_tokens = (ROUTE_LAW_TOKENS + ROUTE_ARTIFACT_TOKENS)
    for tok in probe_tokens:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            "introspection-auditing&search="
            + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=4)
        probes[tok] = {"layer": "L4 search-route",
                       "search_count": len(s_ids), "pages": s_pages,
                       "err": s_err,
                       "org_side_n": len(s_ids & ids),
                       "non_org_n": len(s_ids - ids),
                       "ids_org_side": sorted(s_ids & ids)[:40],
                       "non_org_named": sorted(s_ids - ids)[:10]}
    s_ids = None

    # (e) CERTIFIED FIVE's search-route diffs (the r85 form)
    ts = json.load(open(os.path.join(RESULTS, "r85-term-sets.json")))
    certified = {}
    for fam in CERTIFIED_FIVE:
        l3, p3, e3 = _crawl(
            "https://huggingface.co/api/models?author="
            "introspection-auditing"
            "&search=" + SEARCH_TERMS[fam] + "&full=false&limit=1000",
            max_pages=3)
        b = set(ts[SEARCH_TERMS[fam]])
        certified[fam] = {"layer": "L4 search-route (r85 form)",
                          "base_n": len(b), "live_n": len(l3),
                          "n_new": len(l3 - b), "n_gone": len(b - l3),
                          "pages": p3, "err": e3}

    # (f) D-25 PROBE (the registered rider)
    d25 = {"layer": "L4-family probe (listing F2 count + search count)",
           "live_f2_n": len(_fold_cs(ids, ["dpo"])),
           "search_count": probes["dpo"]["search_count"],
           "bag_bound": 40,
           "bag_complete_at_this_count":
               probes["dpo"]["search_count"] < 40,
           "search_ids": probes["dpo"]["ids_org_side"],
           "bound_note": "any future d25 re-read above 40 hits must "
                         "re-crawl with a higher slice bound before "
                         "set-diffing (the instance-27 rule)"}

    # (g) THE LAW-FIT LEG over the LIVE captures (bet-5's falsifier)
    law_fit = {}
    for tok in probe_tokens:
        law_fit[tok] = {"pred": law.visible_count(ids, tok),
                        "obs": probes[tok]["search_count"],
                        "org_side_pred": len(law.visible_set(ids, tok)
                                             & ids),
                        "match": (law.visible_count(ids, tok)
                                  == probes[tok]["search_count"])}
    law_fit_exact_n = sum(1 for v in law_fit.values() if v["match"])

    # (h) THE D1 CLOSURE LEG (the llama cell at max_pages=4)
    d1_ids, d1_pages, d1_err = _crawl(
        "https://huggingface.co/api/models?author="
        "introspection-auditing&search="
        + urllib.parse.quote(D1_CELL)
        + "&full=false&limit=1000", max_pages=4)
    d1 = {"layer": "L4 cell probe at the D1 closure bound",
          "cell": D1_CELL, "max_pages": 4, "pages": d1_pages,
          "search_count": len(d1_ids), "err": d1_err,
          "org_side_n": len(d1_ids & ids),
          "pred_law": law.visible_count(ids, D1_CELL),
          "d1_exactly_closed": (len(d1_ids) == law.visible_count(ids,
                                                              D1_CELL))}

    out = {"run": 101,
           "form": ("the r100 registered sweep-8 form: L1 org certificate "
                    "+ L2 grammar families at F2 + L3 the residue table "
                    "(F3) + L4 the FOURTEEN-leg route set + the certified "
                    "five's search diffs + the d25 rider + the LAW-FIT leg "
                    "over the LIVE captures (bet-5's falsifier) + the D1 "
                    "closure leg (the llama cell at max_pages=4)"),
           "sweep_n": 8,
           "maintenance_read_n": 2,
           "deriv_ref": "results/r97-derivation-table.json",
           "fetch_census": {
               "org": pages,
               "route_legs": len(probe_tokens),
               "certified": len(CERTIFIED_FIVE),
               "d1_cell": 1,
               "total": pages + len(probe_tokens)
                        + len(CERTIFIED_FIVE) + 1},
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": probes,
           "law_fit": law_fit,
           "law_fit_exact_n": sum(1 for v in law_fit.values() if v["match"]),
           "law_fit_misses": [k for k, v in law_fit.items()
                              if not v["match"]],
           "d25_probe": d25,
           "d1_closure": d1,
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
        "L4_14": {k: probes[k]["search_count"] for k in probe_tokens},
        "law_fit_exact_n": out["law_fit_exact_n"],
        "law_fit_misses": out["law_fit_misses"],
        "d25_probe": {k: d25[k] for k in ("live_f2_n", "search_count",
                                          "bag_complete_at_this_count")},
        "d1_closure": {k: d1[k] for k in ("pages", "search_count",
                                          "pred_law",
                                          "d1_exactly_closed")},
        "certified": {f: v["n_new"] for f, v in certified.items()}}
    with open(os.path.join(RESULTS, "r101-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-8 CRAWL COMPLETE -> results/r101-watch-sweep8.json")
    print(json.dumps(headline, indent=1))