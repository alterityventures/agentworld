#!/usr/bin/env python3
"""run-design-transfer-r100.py — RUN 100: the UNIT-PREFIX LAW's
TRANSFER LEG pre-commit (the r97 pre-commit form, seventh firing;
pure compute on the TRANSFER ORG'S OWN committed listing bytes —
the listing fetch recorded BELOW at execution, before this design
module ran; the design commits predictions BEFORE the 3 search
fetches).

THE TRANSFER TEST [mine]: the law claims the SEARCH ENDPOINT's
matcher, not one org's data. THE OTHER ORG = meta-llama — a grammar
of camel-dash names ('Meta-Llama-3-8B-Instruct', 'CodeLlama-13b-hf').

THE DECISIVE ARM: 'CodeLlama' is ONE camel unit ('codellama' folded).
  token 'llama': the law predicts INVISIBLE for CodeLlama ids
  (midfix of the unit; prefix only at unit starts) — VISIBLE only
  for ids with a unit-START 'llama' (Meta-Llama-... the second
  dash-unit). A camel-SPLITTING index would read CodeLlama ids
  VISIBLE under 'llama'. THE TWO ORGS DISAGREE-SAFE: KeyedPolybius
  (this org) read 'cipher'-INVISIBLE — if CodeLlama reads
  'llama'-VISIBLE at meta-llama, the camel-split question is
  ORG-INDEX-DEPENDENT (the transfer-clause revision, registered
  honestly); if BOTH read midfix-invisible, the law's camel-as-unit
  clause TRANSFERS (the endpoint-level mechanism confirmed).

LEGS (pre-committed from the transfer-org bytes): llama / code /
Meta / Llama / 34b with the byte-expectation + the law prediction
per leg (computed HERE from the listing bytes).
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
OUT = os.path.join(RESULTS, "r100-transfer-expectations.json")
XORG = "meta-llama"
TOKENS = ["llama", "code", "Meta", "Llama", "7b"]


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


def _crawl(base, max_pages=5):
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
    # the ONE listing fetch (recorded here, BEFORE the search fetches)
    xids, xpages, xerr = _crawl(
        "https://huggingface.co/api/models?author=" + XORG
        + "&full=false&limit=1000")
    print("TRANSFER ORG LISTING: %s -> %d unique, %d pages, err=%s"
          % (XORG, len(xids), xpages, xerr))
    legs = {}
    for tok in TOKENS:
        byte_n = len({i for i in xids if tok in i})
        law = m.visible_count(xids, tok)
        legs[tok] = {"byte_expectation": byte_n, "law_prediction": law,
                     "leg_role": ("midfix-arm" if tok == "llama"
                                  else "prefix-arm")}
    out = {"run": 100, "transfer_org": XORG,
           "org_unique": len(xids), "org_pages": xpages, "org_err": xerr,
           "basis": "predictions computed from the transfer org's OWN "
                    "listing bytes (1 fetch) BEFORE the 3 search "
                    "fetches; the law module = sources/battery-runner/"
                    "search-law-r100.py",
           "legs": legs,
           "decisive_arm": "llama-vs-CodeLlama: law says midfix-"
                           "INVISIBLE; camel-split index says VISIBLE; "
                           "this org's answer must agree with the "
                           "committed 'cipher'-invisible KeyedPolybius "
                           "leg or the transfer clause revises",
           "falsifier": "any leg whose observed count matches NEITHER "
                        "the law nor the byte expectation = the "
                        "transfer clause revises (honest miss)"}
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("TRANSFER EXPECTATIONS COMMITTED ->", OUT)
    for tok, r in legs.items():
        print("  %-7s bytes=%-3d law=%-3d %s"
              % (tok, r["byte_expectation"], r["law_prediction"],
                 r["leg_role"]))