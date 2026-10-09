"""watch-sweep3-r96.py — RUN 96: the cross-scale falsifier watch's SWEEP 3
(bet-4 band-closer, $0): the run-95 registered grammar form RE-EXECUTED —
  (a) the ORG CERTIFICATE: the Link-header cursor listing crawl vs the
      committed r93-cursor.json universe (diff-count headline: n_new/n_gone);
  (b) the CERTIFIED FIVE: their SEARCH-route diffs (r85-baseline-consistent,
      the r85 form) AND their listing-fold diffs;
  (c) the GRAMMAR FAMILIES (13): listing-fold vs listing-fold ONLY (the
      ROUTE LAW's own rule: the search endpoint's index is a different
      layer; family diffs computed across routes are phantom class).
  (d) the ROUTE LAW probe set re-run (search-token shapes for the three
      route-law families + the certified five's search counts): the
      route-law bet's falsifier legs (counts hold at {dpo 25, cipher 0,
      verb 27}) — plus the live-listing fold re-derivation.

Run modes: __main__ RE-CRAWLS live (14 fetch groups, each recorded in the
committed record) and rewrites results/r96-watch-sweep3.json.
"""
import json
import os
import urllib.request
import urllib.parse

_HERE = os.path.dirname(os.path.abspath(__file__))
_RESULTS = os.path.join(_HERE, "..", "sources", "battery-runner", "results")
RESULTS = os.path.normpath(_RESULTS)
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
SWEEP = os.path.join(RESULTS, "r96-watch-sweep3.json")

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
# the ROUTE-LAW bet's registered probe tokens (run-95 bet 5)
ROUTE_LAW_TOKENS = ("dpo", "cipher", "ASCIICipher", "Cipher", "cipher ",
                    "rsa", "Polybius", "verb")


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


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=introspection-auditing"
        "&full=false&limit=1000")
    org = {"pages": pages, "unique": len(ids),
           "n_new": len(ids - old), "n_gone": len(old - ids),
           "new_ids": sorted(ids - old)[:40],
           "gone_ids": sorted(old - ids)[:20], "err": err}

    # the certified five's SEARCH-route diffs (r85 form, route-consistent)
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
                                "pages": p3, "err": e3}

    # the GRAMMAR families' diffs: ROUTE-CONSISTENT (live listing fold vs
    # the committed listing's fold — SAME ROUTE both sides, the route law)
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
    for fam, cd in certified_diffs.items():
        famdiffs[fam]["search_route"] = {
            "live_n": cd["live_n"], "n_new": cd["n_new"],
            "n_gone": cd["n_gone"], "err": cd["err"]}

    # the ROUTE-LAW probe set (the r95 bet's falsifier legs, live re-read)
    route_probes = {}
    for tok in ROUTE_LAW_TOKENS:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            "introspection-auditing&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=2)
        route_probes[tok] = {"search_count": len(s_ids), "pages": s_pages,
                             "err": s_err}

    out = {"run": 96,
           "form": "Link-header cursor (org certificate); grammar-derived "
                   "term list + route-consistent family diffs + the "
                   "route-law probe set",
           "sweep_n": 3, "of": 3,
           "bet_ref": "run-93 bet-4 (0.5; falsifier: three cursor sweeps "
                      "all read zero at membership) + run-95 bet-5 "
                      "(the route-law index-shape bet, 0.55)",
           "org": org,
           "family_diffs": famdiffs,
           "route_law_probes": route_probes,
           "route_law": {
               "finding": ("the search endpoint's index is family-blind "
                           "for camel-cased single-token classes; family "
                           "diffs NEVER computed across routes"),
               "registered": ("this sweep re-reads the probe set live: "
                              "the registered counts {dpo 25, cipher 0, "
                              "verb 27} — any move = the index-shape "
                              "bet's falsifier leg")},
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
                          for f, v in famdiffs.items()},
                      "route_probes": route_probes}, indent=1))