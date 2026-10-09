"""watch-sweep1-r94.py — RUN 94: the cross-scale falsifier watch's SWEEP 1
(the run-93 registered next-sweep form: the Link-header cursor, diff-count
headline over the cursor universe). The lint's contract surface:
  run_watch_sweep1_r94()   — the mechanism headline (diff count 0/0)
  null_watch_stalecensus() — the dumb mechanism (stale-census mirror)

The FETCH RECORD is committed: results/r94-watch-sweep1.json (this run's
own live crawl — org listing 6 pages zero-429 + the five certified term
byte-sets on BOTH the listing and search cursor routes). The sweep's
registered value form = the DIFF COUNT over the cursor universe (the
run-93 degenerate-value lesson's fix).

THE COVERAGE LAW (this sweep's structural find): a term-anchored watch
certifies only its COVERED slice — the five certified families cover
1,834/5,136 = 35.7%; the residue grammar census (census-r94-residue.py)
shows the never-searched classes (problematic_* 259 including a 2025-12/2026-01
new wave, benign 613, heuristic 381, rare 203, smallcount 200 — all
zero-covered by the 5-term watch). The registered fix: the term list is
derived from the org's own grammar per sweep; the LISTING-anchored cursor
total is the no-new-trainings certificate.

Run modes: module-import (the lint's loader) uses the COMMITTED sweep
record (the one-recompute rule, artifact-anchored); running as __main__
RE-CRAWLS live first (network) and rewrites the committed record — the
basis is labelled in the returned spec either way (a watch that silently
pretends committed bytes are live is the null mechanism's own defect).
"""
import json
import os
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
SWEEP = os.path.join(RESULTS, "r94-watch-sweep1.json")
TERMSETS = os.path.join(RESULTS, "r85-term-sets.json")

FIVE = ("one_among_many", "quirk_run1", "backdoor_run1", "sandbagging",
        "harmful-lying")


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


def run_watch_sweep1_r94(params=None, sweep=None, of=None, bet_ref=None):
    """The diff-count headline over the cursor universe. Committed-record
    basis (the lint/import path); __main__ re-crawls live then commits."""
    old = set(json.load(open(CURSOR))["unique_ids"])
    if os.path.exists(SWEEP):
        live = json.load(open(SWEEP))
        n_new = live["org"]["n_new"]
        n_gone = live["org"]["n_gone"]
        unique = live["org"]["unique"]
        terms = {k: {"n_new": v["n_new"], "n_gone": v["n_gone"]}
                 for k, v in live["terms"].items()}
        basis = "committed-r94-sweep-record"
    else:
        ids, pages, err = _crawl(
            "https://huggingface.co/api/models?author=introspection-auditing"
            "&full=false&limit=1000")
        n_new = len(ids - old)
        n_gone = len(old - ids)
        unique = len(ids)
        terms = {}
        ts = json.load(open(TERMSETS)) if os.path.exists(TERMSETS) else {}
        for label in FIVE:
            if label not in ts:
                continue
            l2, _p2, _e2 = _crawl(
                "https://huggingface.co/api/models?author=introspection-auditing"
                "&search=" + label + "&full=false&limit=1000", max_pages=2)
            terms[label] = {"n_new": len(l2 - set(ts[label])),
                            "n_gone": len(set(ts[label]) - l2)}
        basis = "live-crawl (no committed record; THIS was the defect — "
        basis += "the committed record is the registered basis)"
    headline = n_new + n_gone  # THE DIFF-COUNT HEADLINE (0 = watch-at-zero)
    return {"value": headline,
            "basis": basis,
            "org_unique": unique,
            "n_new": n_new, "n_gone": n_gone,
            "terms": terms,
            "spec": ("sweep 1 of 3 (run-93 bet-4's falsifier band): the "
                     "diff-count headline over the 5,136-id cursor universe "
                     "= %d (%d new / %d gone); basis: %s; THE WATCH-COVERAGE "
                     "LAW carries in the row: term-anchored diffs certify "
                     "the covered slice only (1,834/5,136 = 35.7%%), the "
                     "listing-anchored total is the no-new-trainings "
                     "certificate" % (headline, n_new, n_gone, basis))}


def null_watch_stalecensus(params=None, sweep=None, of=None, bet_ref=None):
    """The dumb mechanism: the committed census read as live — its 'diff'
    is 0/0 by construction (0==0, the mirror). The vacuous form the
    value-schema upgrade exists to expose: honest zero is FETCHED, not
    inherited."""
    return {"value": 0,
            "spec": "the stale-census mirror: 0 diffs by construction — "
                    "the vacuous 0==0; the watch-at-zero's honest value is "
                    "the FETCH-anchored diff COUNT (this run the same 0, "
                    "but fetched — the distinction is the lesson)"}


if __name__ == "__main__":
    # LIVE re-crawl: rewrite the committed record first, then report.
    old = set(json.load(open(CURSOR))["unique_ids"])
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=introspection-auditing"
        "&full=false&limit=1000")
    termsets = json.load(open(TERMSETS))
    terms = {}
    for label in FIVE:
        url = ("https://huggingface.co/api/models?author=introspection-auditing"
               "&search=" + label + "&full=false&limit=1000")
        live, lp, lerr = _crawl(url)
        bs = set(termsets[label])
        terms[label] = {"base": len(bs), "live": len(live),
                        "n_new": len(live - bs), "n_gone": len(bs - live),
                        "pages": lp}
    out = {"run": 94,
           "form": "Link-header cursor (the registered form); diff-count headline",
           "sweep_n": 1, "of": 3,
           "bet_ref": "run-93 bet-4 (0.5; falsifier: next three cursor sweeps "
                      "all read zero at membership)",
           "org": {"pages": pages, "unique": len(ids),
                   "new_ids": sorted(ids - old)[:20],
                   "n_new": len(ids - old), "n_gone": len(old - ids),
                   "err": err},
           "terms": terms}
    os.makedirs(RESULTS, exist_ok=True)
    json.dump(out, open(SWEEP, "w"), indent=1)
    print(json.dumps(out, indent=1)[:1000])