"""watch-sweep4-r97.py — RUN 97: the cross-scale falsifier watch's
SWEEP 4 (the RESIDUE-INCLUSIVE form, $0): the coverage law's completion
—
  (a) the ORG CERTIFICATE: the Link-header cursor listing crawl vs the
      committed r93-cursor.json universe (n_new/n_gone at membership);
  (b) the GRAMMAR FAMILIES (13): route-consistent listing-fold diffs
      (the r95/r96 form; the route law's rule);
  (c) NEW — THE RESIDUE-INCLUSIVE DERIVATION TABLE: every class in the
      committed r97-derivation-table.json (the census's own grammar
      derivation, exhaustive with two_setting) diffed live-vs-base at
      the LISTING layer (route-consistent: both sides the same fold);
  (d) the ROUTE-LAW probe set (the r95 bet-5's falsifier legs:
      {dpo 25, cipher 0, verb 27} + the wider tokens);
  (e) the certified five's search-route diffs (the r85 form, both
      routes the r95/r96 precedent).

LAYER STAMPING (the census-layer law): every committed count carries
its layer (L1 org-membership / L2 grammar families / L3 residue
derivation table / L4 search route).

Run modes: __main__ RE-CRAWLS live (each fetch group recorded in the
committed record) and rewrites results/r97-watch-sweep4.json.
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import importlib
import importlib.util

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
SWEEP = os.path.join(RESULTS, "r97-watch-sweep4.json")
DERIV = os.path.join(RESULTS, "r97-derivation-table.json")
_HERE_P = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE_P)
# the hyphen-class loader surface [inline, the run's own class]: a
# hyphen-named file's importable name carries the hyphens; import
# statements cannot express it — the loader goes by absolute path.
import importlib.machinery as _mach
import importlib.util as _util


def _lg_load(stem):
    _p = os.path.join(_HERE_P, stem + ".py")
    _loader = _mach.SourceFileLoader(stem, _p)
    _spec = _util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


m97 = _lg_load("residue-grammar-r97")   # the ONE pattern table (repo module)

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
        except Exception as e:  # noqa: BLE001 — the watch never crashes a run
            return seen, pages, repr(e)[:200]
    return seen, pages, err


def _fold(ids, tokens):
    return {i for i in ids
            if any(t in i.lower() for t in tokens)}


def _fold_full(ids, tokens):
    return {i for i in ids
            if any(t in i for t in tokens)}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    deriv = json.load(open(DERIV))

    # (a) ORG CERTIFICATE (L1)
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=introspection-auditing"
        "&full=false&limit=1000")
    org = {"layer": "L1 org-membership",
           "pages": pages, "unique": len(ids),
           "n_new": len(ids - old), "n_gone": len(old - ids),
           "new_ids": sorted(ids - old)[:40],
           "gone_ids": sorted(old - ids)[:20], "err": err}

    # (b) GRAMMAR FAMILIES (L2, route-consistent)
    famdiffs = {}
    for fam, toks in FAMILIES.items():
        live = _fold_full(ids, toks)
        base = _fold_full(old, toks)
        famdiffs[fam] = {
            "layer": "L2 grammar-family (listing fold, route-consistent)",
            "class": ("certified" if fam in CERTIFIED_FIVE else "grammar"),
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40], "gone": sorted(base - live)[:40]}

    # (c) RESIDUE-INCLUSIVE DERIVATION TABLE (L3)
    #     every residue class re-derived from the derivation module,
    #     the fold applied to full ids (basename = after the org/)
    res_classes = [k for k in deriv["r97_table"]
                   if k != "UNMATCHED_after_two_setting"]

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
            "layer": "L3 residue-derivation table (listing fold)",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40], "gone": sorted(base - live)[:40]}
    # the UNMATCHED leg: ids matching NO pattern
    def unmatched_set(idset):
        out = set()
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            if m97.fold(lo) == "UNMATCHED":
                out.add(i)
        return out
    resdiffs["UNMATCHED"] = {
        "layer": "L3 residue-derivation table (listing fold)",
        "base_n": len(unmatched_set(old)), "live_n": len(unmatched_set(ids)),
        "n_new": len(unmatched_set(ids) - unmatched_set(old)),
        "n_gone": len(unmatched_set(old) - unmatched_set(ids)),
        "new": sorted(unmatched_set(ids) - unmatched_set(old))[:20],
        "gone": sorted(unmatched_set(old) - unmatched_set(ids))[:20]}

    # (d) ROUTE-LAW PROBE SET (L4)
    route_probes = {}
    for tok in ROUTE_LAW_TOKENS:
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

    out = {"run": 97,
           "form": ("the RESIDUE-INCLUSIVE grammar form: L1 org "
                    "certificate + L2 grammar families (route-"
                    "consistent) + L3 the derivation table's classes "
                    "(the coverage law's completion) + L4 the route-law "
                    "probe set + the certified five's search diffs"),
           "sweep_n": 4, "of": 3,
           "deriv_ref": "results/r97-derivation-table.json",
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": route_probes,
           "certified_five": certified}
    with open(SWEEP, "w") as f:
        json.dump(out, f, indent=1)

    # the CONSOLE HEADLINE (file-read form: the runner writes this to a
    # file, the gate reads the file — the cron-guard class)
    headline = {
        "org": {k: org[k] for k in ("pages", "unique", "n_new", "n_gone",
                                    "err")},
        "L2_nonzero": {f: {k: v[k] for k in ("base_n", "live_n", "n_new",
                                             "n_gone")}
                       for f, v in famdiffs.items()
                       if v["n_new"] or v["n_gone"]},
        "L3_nonzero": {f: {k: v[k] for k in ("base_n", "live_n", "n_new",
                                             "n_gone")}
                       for f, v in resdiffs.items()
                       if v["n_new"] or v["n_gone"]},
        "L4": {k: v["search_count"] for k, v in route_probes.items()},
        "certified": {f: v["n_new"] for f, v in certified.items()}}
    with open(os.path.join(RESULTS, "r97-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-4 CRAWL COMPLETE -> results/r97-watch-sweep4.json")
    print(json.dumps(headline, indent=1))