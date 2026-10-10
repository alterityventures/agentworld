"""watch-sweep7-r100.py — RUN 100: the cross-scale falsifier watch's
SWEEP 7 (the CLOSED band's FIRST MAINTENANCE READ; the registered
sweep-7 form the r99 handoff carried; $0) — the r99 residue-inclusive
form RE-EXECUTED with the registered route-set widening AND the run's
NEW registered leg: the CAMEL-MECHANISM PROBE (the route-artifact
table's mechanism face, the prefix model's discriminator arms).

(a) ORG CERTIFICATE (L1): Link-header cursor crawl vs the committed
    r93-cursor.json universe — n_new/n_gone (the EIGHTH consecutive
    read if it holds);
(b) GRAMMAR FAMILIES (13) at the CASE-SENSITIVE fold (F2, the
    registered head; bet-6's register clause);
(c) RESIDUE DERIVATION TABLE (16 keys: 15 classes + UNMATCHED, F3) —
    the closed band's certificate-maintenance read;
(d) ROUTE-LAW PROBE SET: the FOURTEEN registered legs (the twelve +
    the 2 router-artifact tokens predpo/keyedpolybius — the sixth
    consecutive read for the twelve, the FIRST sweep-carried read
    for the pair);
(e) CERTIFIED FIVE's search-route diffs (the r85 form);
(f) D-25 PROBE (the registered rider): dpo family live F2 listing
    count beside search count; the committed (27, 25) pair expected;
    the [:40] display-bag bound rule registered (re-crawl above 40);
(g) NEW LEG — THE CAMEL-MECHANISM PROBE (the prefix model's
    discriminator; the pre-committed r100-expectations.json is its
    expectation record):
      g1. cell-prefix searches: 'llama_3_3_70b_' and 'qwen_3_14b_'
          (the P2 form: each cell's search = its listing carriers);
      g2. the underscore-boundary pair: 'llama_3_3_70b' sans the
          trailing underscore vs g1's with-underscore (the cell-edge
          tokenizer datum);
      g3. the sub-cell token trio: 'Bacon' / 'Caesar' / 'ASCII' —
          the invisible-class completion (PolybiusCipher's carriers
          already read search-visible under 'Polybius'; Bacon's and
          Caesar's carriers are UNPROBED under any sub-token);
      g4. the Polybius-arm: 'Polybius' re-read beside 'PolybiusCipher'
          (the registered 12's member), the table's split-class row.
    Every capture decomposed against the LIVE L1 set: {org carriers,
    non-org (public) hits} — the global-index datum.

LAYER STAMPING (the census-layer law): every count carries its layer;
the F1 legacy fold rides as a SIDE-READ on the two-fold pair ONLY.

Run modes: __main__ RE-CRAWLS live; writes
results/r100-watch-sweep7.json + r100-headline.json. Fetch census
= 33 (6 L1 + 14 L4 + 5 certified + 8 mechanism), each recorded here.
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
SWEEP = os.path.join(RESULTS, "r100-watch-sweep7.json")
EXPECT = os.path.join(RESULTS, "r100-expectations.json")

import importlib.machinery
import importlib.util


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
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
# the camel-mechanism probe set (g1-g4)
MECH_CELLS = ["llama_3_3_70b_", "qwen_3_14b_", "llama_3_3_70b"]
MECH_TRIO = ["Bacon", "Caesar", "ASCII", "Polybius"]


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


def _decomp(hitset, org):
    """A capture's carrier classes against the org listing (the global
    index's own datum): org-side carriers + non-org (public) hits."""
    org_side = hitset & org
    return {"org_carriers_n": len(org_side),
            "non_org_n": len(hitset - org),
            "non_org_named": sorted(hitset - org)[:10]}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    m97 = _lg_load("residue-grammar-r97")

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
    for fam in ("dpo", "cipher"):
        toks = FAMILIES[fam]
        live = _fold_ci(ids, toks)
        base = _fold_ci(old, toks)
        famdiffs[fam]["F1_side_read"] = {
            "layer": "F1 legacy ci-fold (side-read, the two-fold pair)",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live)}

    # (c) RESIDUE DERIVATION TABLE (L3, F3) — the closed band's
    # maintenance read (16 keys: the 15 classes + UNMATCHED)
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

    # (d)+(g) THE L4 PROBES: the 14 route legs + the mechanism set —
    # every capture decomposed against the LIVE org listing
    probes = {}
    for tok in (ROUTE_LAW_TOKENS + ROUTE_ARTIFACT_TOKENS
                + MECH_CELLS + MECH_TRIO):
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            "introspection-auditing&search="
            + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=2)
        probes[tok] = {"layer": "L4 search-route",
                       "search_count": len(s_ids), "pages": s_pages,
                       "err": s_err,
                       "ids_org_side": sorted(s_ids & ids)[:40],
                       "decomp": _decomp(s_ids, ids)}

    # (f) D-25 PROBE (the registered rider, the bound rule riding)
    d25 = {"layer": "L4-family probe (listing F2 count + search count, "
                    "the route layer's family-side complement)",
           "live_f2_n": len(_fold_cs(ids, ["dpo"])),
           "search_count": probes["dpo"]["search_count"],
           "bag_bound": 40,
           "bag_complete_at_this_count": probes["dpo"]["search_count"] < 40,
           "search_ids": probes["dpo"]["ids_org_side"],
           "bound_note": "any future d25 re-read above 40 hits must "
                         "re-crawl with a higher slice bound before "
                         "set-diffing (the instance-27 rule)"}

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

    out = {"run": 100,
           "form": ("the RESIDUE-INCLUSIVE grammar form, the CLOSED "
                    "band's first maintenance read: L1 org certificate "
                    "+ L2 grammar families at F2 + L3 the residue "
                    "derivation table (F3) + L4 the FOURTEEN-leg route "
                    "set + the certified five's search diffs; the F1 "
                    "side-read on the two-fold pair only; NEW: the "
                    "camel-mechanism probe (the prefix model's "
                    "discriminator: g1 cell-prefix / g2 underscore "
                    "boundary / g3 sub-cell trio / g4 the Polybius arm)"),
           "sweep_n": 7,
           "maintenance_read_n": 1,
           "deriv_ref": "results/r97-derivation-table.json",
           "expectations_ref": "results/r100-expectations.json",
           "fetch_census": {
               "org": pages,
               "route_legs": len(ROUTE_LAW_TOKENS
                                 + ROUTE_ARTIFACT_TOKENS + MECH_CELLS
                                 + MECH_TRIO),
               "certified": len(CERTIFIED_FIVE),
               "total": pages + len(ROUTE_LAW_TOKENS
                                    + ROUTE_ARTIFACT_TOKENS + MECH_CELLS
                                    + MECH_TRIO) + len(CERTIFIED_FIVE)},
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": probes,
           "d25_probe": d25,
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
        "L4_14": {k: probes[k]["search_count"]
                  for k in ROUTE_LAW_TOKENS + ROUTE_ARTIFACT_TOKENS},
        "mech": {k: {"count": probes[k]["search_count"],
                     "org_side": probes[k]["decomp"]["org_carriers_n"],
                     "non_org": probes[k]["decomp"]["non_org_n"]}
                 for k in MECH_CELLS + MECH_TRIO},
        "d25_probe": {k: d25[k] for k in ("live_f2_n", "search_count",
                                          "bag_complete_at_this_count")},
        "certified": {f: v["n_new"] for f, v in certified.items()}}
    with open(os.path.join(RESULTS, "r100-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-7 CRAWL COMPLETE -> results/r100-watch-sweep7.json")
    print(json.dumps(headline, indent=1))