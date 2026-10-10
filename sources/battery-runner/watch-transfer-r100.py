"""watch-transfer-r100.py — RUN 100: the TRANSFER LEGS (the
pre-committed r100-transfer-expectations.json met LIVE; 3 fetches,
HF-org-API only, each recorded — the tokens {llama, code, Meta}).

The decisive arm [registered]: 'llama' at meta-llama. The law predicts
57 (the Meta-Llama unit-start ids — CodeLlama's camel-midfix form
INVISIBLE); a camel-splitting index predicts 70 (all); the cs-model
predicts 69. The org's answer AGREES with the committed KeyedPolybius
'cipher'-invisible leg or the transfer clause revises.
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
                for m2 in items:
                    if isinstance(m2, dict) and m2.get("id"):
                        seen.add(m2["id"])
                pages += 1
                link = resp.headers.get("Link")
                url = (link.split("<")[1].split(">")[0]
                       if link and 'rel="next"' in link else None)
        except Exception as e:
            return seen, pages, repr(e)[:200]
    return seen, pages, err


if __name__ == "__main__":
    m = _lg_load("search-law-r100")
    x = json.load(open(os.path.join(RESULTS,
                                    "r100-transfer-expectations.json")))
    xids = None  # the listing is NOT re-fetched: the org read 70 ids
    # the expectations' org census + the search captures below re-fetch
    # NOTHING — the three search fetches only; set-differences run
    # against the pre-committed byte_expectations (count-level; the
    # bag rule rides all set claims)
    legs_out = {}
    for tok in ("llama", "code", "Meta"):
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            "meta-llama&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000")
        paper = x["legs"][tok]
        legs_out[tok] = {
            "observed": len(s_ids),
            "byte_expectation": paper["byte_expectation"],
            "law_prediction": paper["law_prediction"],
            "matches_law": len(s_ids) == paper["law_prediction"],
            "matches_bytes": len(s_ids) == paper["byte_expectation"],
            "pages": s_pages, "err": s_err,
            "ids": sorted(s_ids)[:40],
            "capture_complete_below_bound": len(s_ids) < s_pages * 1000,
        }
    n_law = sum(1 for r in legs_out.values() if r["matches_law"])
    n_legs = len(legids := legs_out)
    missed = [k for k, r in legs_out.items()
              if not r["matches_law"] and not r["matches_bytes"]]
    if not missed and n_law == n_legs:
        verdict = ("TRANSFER HOLDS: the law takes all %d legs at "
                   "meta-llama — the midfix arm read its prediction; "
                   "the camel-as-unit clause is the ENDPOINT's matcher "
                   "(two orgs, one law)" % n_legs)
    elif not missed:
        verdict = ("TRANSFER SPLIT: the law took %d/%d at meta-llama "
                   "(bytes matched the rest); the transfer clause "
                   "revises per-leg" % (n_law, n_legs))
    else:
        verdict = ("TRANSFER MISS: legs %s match NEITHER law nor bytes "
                   "— the transfer clause revises (honest miss)"
                   % ", ".join(missed))
    out = {"run": 100, "leg": "the TRANSFER legs (live)",
           "transfer_org": x["transfer_org"],
           "basis": "3 fetches, HF-org-API only (org-scoped searches); "
                    "the listing bytes pre-committed (1 fetch in the "
                    "expectations record)",
           "legs": legs_out, "model_verdict": verdict,
           "law_legs": n_law, "n_legs": n_legs, "neither": missed}
    with open(os.path.join(RESULTS, "r100-transfer.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(verdict)
    for tok, r in legs_out.items():
        print("  %-6s obs=%-3d bytes=%-3d law=%-3d %s"
              % (tok, r["observed"], r["byte_expectation"],
                 r["law_prediction"],
                 "LAW" if r["matches_law"] else
                 ("BYTES" if r["matches_bytes"] else "NEITHER")))