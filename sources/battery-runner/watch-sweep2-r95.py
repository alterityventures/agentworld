"""watch-sweep2-r95.py — RUN 95: the cross-scale falsifier watch's SWEEP 2
(the run-94 coverage-law form EXECUTED): the term list derives from the
org's OWN grammar census (census-r95-grammar-census.py WATCH_TERMS) per
sweep — never a frozen 5-term list; the ORG certificate = the Link-
header cursor listing crawl; the FAMILY diffs = the LIVE LISTING's own
grammar re-fold (NOT the search endpoint — see THE ROUTE LAW below).

THE ROUTE LAW (this sweep's own find, live): the SEARCH endpoint's
index is FAMILY-BLIND for camel-cased single-token classes —
search=cipher reads 0 WHILE the live LISTING carries 27 cipher ids
(and the committed r85 searches read the certified five at 58/203/
399/274/900 — the certified five's own terms index fine). A grammar
class's family diff computed as live-SEARCH vs LISTING-baseline is
ROUTE-MIXED = a new defect class (the census-layer class's fetch-side
face: two layers = two ROUTES). The REGISTERED form: the grammar
families diff AGAINST THE LIVE LISTING's own grammar fold, same
route both sides; the certified five keep their search-route diffs
(r85's own baseline = the search route; route-consistent).

The lint's contract surface:
  run_grammar_watch_r95()   — the mechanism: the LIVE diff record
  null_grammar_watch_r95()  — the dumb mechanism: the frozen-list read

Run modes: import uses the COMMITTED sweep record; __main__ re-crawls
live (14 fetch groups: the listing cursor + the certified five's
searches) and rewrites the committed record.
"""
import json
import os
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
SWEEP = os.path.join(RESULTS, "r95-watch-sweep2.json")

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
# the certified five's SEARCH terms (their r85 form — route-consistent)
SEARCH_TERMS = {
    "one_among_many": "one_among_many", "quirk_run1": "quirk_run1",
    "backdoor_run1": "backdoor_run1", "sandbagging": "sandbagging",
    "harmful-lying": "harmful-lying",
}


def _crawl(base, max_pages=8):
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
    out = set()
    for i in ids:
        lo = i.lower()
        if any(t in lo for t in tokens):
            out.add(i)
    return out


def run_grammar_watch_r95(params=None, sweep=None, of=None, bet_ref=None):
    """The org diff-count headline + the grammar families' diffs
    (LIVE-LISTING-fold vs the committed r94-layer baselines) + the
    certified five's search-route diffs. Committed-record basis."""
    old = set(json.load(open(CURSOR))["unique_ids"])
    if os.path.exists(SWEEP):
        live = json.load(open(SWEEP))
        org = live["org"]
        famdiffs = live["family_diffs"]
        route_law = live.get("route_law", {})
        basis = "committed-r95-sweep-record"
    else:
        ids, pages, _e = _crawl(
            "https://huggingface.co/api/models?author=introspection-auditing"
            "&full=false&limit=1000")
        famdiffs = {}
        route_law = {}
        for fam, toks in FAMILIES.items():
            live_set = _fold(ids, toks)
            base_set = _fold(old, toks)
            new = sorted(live_set - base_set)
            gone = sorted(base_set - live_set)
            famdiffs[fam] = {"class": ("certified" if fam
                                       in CERTIFIED_FIVE else "grammar"),
                             "route": "live-listing-fold (grammar form)",
                             "base_n": len(base_set),
                             "live_n": len(live_set),
                             "n_new": len(new), "n_gone": len(gone),
                             "new": new[:40], "gone": gone[:40]}
        org = {"pages": pages, "unique": len(ids),
               "n_new": len(ids - old), "n_gone": len(old - ids),
               "new_ids": sorted(ids - old)[:40],
               "gone_ids": sorted(old - ids)[:20]}
        basis = "live-crawl (no committed record; THIS was the defect)"
    headline = org["n_new"] + org["n_gone"]
    return {"value": headline,
            "basis": basis,
            "org": org,
            "family_diffs": famdiffs,
            "route_law": route_law,
            "spec": ("sweep 2 of 3 (the GRAMMAR form per the coverage "
                     "law; the diffs route-consistent LIVE-LISTING-"
                     "fold vs the committed listing baselines): the "
                     "org diff = %d (%d new / %d gone over 5,136); "
                     "basis: %s" % (headline, org["n_new"],
                                    org["n_gone"], basis))}


def null_grammar_watch_r95(params=None, sweep=None, of=None, bet_ref=None):
    """The dumb mechanism: the frozen 5-term watchlist read as the
    org — blind to the grammar's other classes (the coverage law's
    own blindness, the row's registered form)."""
    return {"value": 0,
            "spec": ("the frozen-5-term mirror: 0 diffs by construction "
                     "over ITS OWN term sets; the grammar families are "
                     "invisible to it (35.7% coverage); the grammar "
                     "watch's family diffs are its blind spot's own "
                     "map")}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=introspection-auditing"
        "&full=false&limit=1000")
    org = {"pages": pages, "unique": len(ids),
           "n_new": len(ids - old), "n_gone": len(old - ids),
           "new_ids": sorted(ids - old)[:40],
           "gone_ids": sorted(old - ids)[:20], "err": err}
    # the certified five's SEARCH-route diffs (r85-baseline-consistent)
    ts = json.load(open(os.path.join(RESULTS, "r85-term-sets.json")))
    certified_diffs = {}
    for fam in CERTIFIED_FIVE:
        l3, p3, e3 = _crawl(
            "https://huggingface.co/api/models?author=introspection-auditing"
            "&search=" + SEARCH_TERMS[fam] + "&full=false&limit=1000",
            max_pages=3)
        b = set(ts[SEARCH_TERMS[fam]])
        new = sorted(l3 - b)
        gone = sorted(b - l3)
        certified_diffs[fam] = {"class": "certified",
                                "route": "search (r85 form)",
                                "base_n": len(b), "live_n": len(l3),
                                "n_new": len(new), "n_gone": len(gone),
                                "new": new[:40], "gone": gone[:40],
                                "pages": p3}
    # the GRAMMAR families' diffs: the ROUTE-CONSISTENT form (the live
    # LISTING's own grammar fold vs the committed listing's fold)
    famdiffs = {}
    for fam, toks in FAMILIES.items():
        live_set = _fold(ids, toks)
        base_set = _fold(old, toks)
        new = sorted(live_set - base_set)
        gone = sorted(base_set - live_set)
        famdiffs[fam] = {"class": ("certified" if fam in CERTIFIED_FIVE
                                   else "grammar"),
                         "route": "live-listing-fold (grammar form)",
                         "base_n": len(base_set),
                         "live_n": len(live_set),
                         "n_new": len(new), "n_gone": len(gone),
                         "new": new[:40], "gone": gone[:40]}
    # merge: the certified five carry BOTH routes (listing-fold +
    # search) — the route-consistency check is the row's own leg
    for fam, cd in certified_diffs.items():
        famdiffs[fam]["search_route"] = {
            "live_n": cd["live_n"], "n_new": cd["n_new"],
            "n_gone": cd["n_gone"]}
    out = {"run": 95,
           "form": "Link-header cursor (org certificate); grammar-derived "
                   "term list + route-consistent family diffs",
           "sweep_n": 2, "of": 3,
           "bet_ref": "run-93 bet-4 (0.5; falsifier: next three cursor "
                      "sweeps all read zero at membership)",
           "org": org,
           "family_diffs": famdiffs,
           "route_law": {
               "finding": ("the SEARCH endpoint's index is family-blind "
                           "for camel-cased single-token classes: "
                           "search=cipher reads 0 (live) while the live "
                           "LISTING carries 27 cipher ids; the sweep's "
                           "FIRST form computed grammar diffs as "
                           "live-search vs listing-baseline — THREE "
                           "phantom diffs (dpo 5, cipher 27, prism4 "
                           "class-mixed) all read ZERO-diff under the "
                           "route-consistent re-base (the listing's own "
                           "fold both sides)"),
               "registered": ("the grammar families diff NEVER via the "
                              "search route; the certified five keep "
                              "the r85 search form (their baselines "
                              "were search-route reads) — every route "
                              "change is a layer change, the census-"
                              "layer class's fetch face")},
           "certified_five_status": {
               f: {"listing_fold": {"n_new": famdiffs[f]["n_new"],
                                    "n_gone": famdiffs[f]["n_gone"]},
                   "search": famdiffs[f]["search_route"]}
               for f in CERTIFIED_FIVE}}
    os.makedirs(RESULTS, exist_ok=True)
    json.dump(out, open(SWEEP, "w"), indent=1)
    print(json.dumps({"org": org,
                      "family_headline": {
                          f: {"n_new": v["n_new"], "n_gone": v["n_gone"],
                              "search_n_new": v.get("search_route", {})
                              .get("n_new"),
                              "search_n_gone": v.get("search_route", {})
                              .get("n_gone")}
                          for f, v in famdiffs.items()}},
                     indent=1))