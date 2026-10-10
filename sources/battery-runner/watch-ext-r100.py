"""watch-ext-r100.py — RUN 100: the CAMEL-MECHANISM EXTENSION (the
pre-committed r100-expectations-ext.json's 10 legs, LIVE; 10 fetches,
HF-org-API only, each recorded).

Reads the committed byte papers, fetches each token's search route
(org-scoped, max_pages=2 — every capture far below bound), records
(observed, byte_expectation, v2_prediction, cs_prediction, MATCH
per model, ids) per leg, and the run's MODEL VERDICT (the legs' joint
decision; the honest-miss class if any leg matches neither).
"""
import importlib.machinery
import importlib.util
import json
import os
import urllib.parse
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


def _crawl(base, max_pages=2):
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


if __name__ == "__main__":
    m = _lg_load("run-design-ext-r100")
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    old = set(cur["unique_ids"])
    legs_out = {}
    for tok in m.EXT_TOKENS:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            "introspection-auditing&search="
            + urllib.parse.quote(tok) + "&full=false&limit=1000")
        org_hits = {i for i in s_ids if i in old}
        n = len(org_hits)
        byte_n = len({i for i in old if tok in i})
        v2 = len({i for i in old
                  if m.v2_visible(i.split("/", 1)[1], tok)})
        cs = len({i for i in old if m.cs_visible(i, tok)})
        legs_out[tok] = {
            "observed": n, "byte_expectation": byte_n,
            "v2_prediction": v2, "cs_prediction": cs,
            "matches_v2": n == v2, "matches_cs": n == cs,
            "pages": s_pages, "err": s_err,
            "ids": sorted(org_hits)[:24],
            "capture_complete_below_bound": len(s_ids) < s_pages * 1000}

    n_v2 = sum(1 for r in legs_out.values() if r["matches_v2"])
    n_cs = sum(1 for r in legs_out.values() if r["matches_cs"])
    n_legs = len(legs_out)
    missed = [k for k, r in legs_out.items()
              if not r["matches_v2"] and not r["matches_cs"]]
    if not missed and n_v2 == n_legs:
        verdict = ("MODEL-V2 (ci-prefix, camel-as-unit-part) TAKES ALL "
                   "%d LEGS — the route-artifact mechanism named at the "
                   "matcher level: folded-prefix over delimiter-units, "
                   "no case sensitivity, no camel splitting"
                   % n_legs)
    elif not missed and n_cs == n_legs:
        verdict = ("MODEL-CS takes all legs — CONTRADICTS the committed "
                   "'Cipher'->0 leg; the model program FAILS (the "
                   "honest miss class reported)")
    elif not missed:
        verdict = ("SPLIT: v2 takes %d/%d, cs takes %d/%d — the models "
                   "partition the legs; read the partition's own shape"
                   % (n_v2, n_legs, n_cs, n_legs))
    else:
        verdict = ("HONEST MISS: %d leg(s) match NEITHER model: %s — "
                   "the byte-derived-model program fails at those "
                   "families" % (len(missed), ", ".join(missed)))

    out = {"run": 100, "leg": "camel-mechanism EXTENSION (live)",
           "basis": "10 fetches, HF-org-API only (org-scoped searches), "
                    "each recorded here + decomposed to org-side",
           "models_ref": "results/r100-expectations-ext.json",
           "legs": legs_out,
           "model_verdict": verdict,
           "v2_legs": n_v2, "cs_legs": n_cs, "n_legs": n_legs,
           "neither_legs": missed}
    OUTP = os.path.join(RESULTS, "r100-camel-mechanism.json")
    with open(OUTP, "w") as f:
        json.dump(out, f, indent=1)
    print(verdict)
    for tok, r in legs_out.items():
        print("  %-24s obs=%-2d bytes=%-2d v2=%-2d cs=%-2d %s"
              % (tok, r["observed"], r["byte_expectation"],
                 r["v2_prediction"], r["cs_prediction"],
                 "V2" if r["matches_v2"] else
                 ("CS" if r["matches_cs"] else "NEITHER")))