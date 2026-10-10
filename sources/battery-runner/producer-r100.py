"""producer-r100.py — RUN 100: the unit-prefix law row's producers
(the lint's import surface).

Mechanism (run_law_fit_r100): recomputes the UNIT-PREFIX LAW's
predictions over the committed r93-cursor bytes for the run's
REGISTERED 24-leg token set (the 14 route legs + the 10 extension
legs) and counts the legs whose prediction matches the sweep-7
record's OBSERVED org-side captures EXACTLY. The mechanism's
headline = the number of exact-fit legs (24 exists only if the law
AND the live captures both hold — the first two sweeps' record
cannot carry the extension's 10).

Null (null_cs_substring_r100): the killed cs-substring model
(the lint's dumb-mechanism form, carried as the swap): predicts each
leg's visible count = the token's case-sensitive carrier count in
the same bytes; its fit count = the legs whose cs prediction matches
the same observed captures (the model already killed by
'Cipher'->0 rides anyway — the honest swap).

Expected: mechanism 24 vs null ~7 — the gap = the case/delimiter/
prefix structure the law carries and the cs model cannot read.
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")

import importlib.machinery
import importlib.util


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


LEGS_24 = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ", "rsa",
           "Polybius", "verb", "AcrosticCipher", "PolybiusCipher",
           "BaconCipher", "CaesarCipher",
           "predpo", "keyedpolybius",
           "AutokeyCipher", "autokey", "EndSpeakCipher", "endspeak",
           "SimpleRSACipher", "RSA", "WalnutSubstitutionCipher",
           "Walnut", "ascii", "acrostic"]


def _observed():
    sw = json.load(open(os.path.join(RESULTS, "r100-watch-sweep7.json")))
    ext = json.load(open(os.path.join(RESULTS, "r100-camel-mechanism.json")))
    obs = {k: v["search_count"] for k, v in
           sw["route_law_probes"].items()}
    for k, v in ext["legs"].items():
        obs[k] = v["observed"]
    return obs


def run_law_fit_r100(params=None, sweep=None, form=None, bet_ref=None,
                     fetch_census=None):
    """The mechanism: the law's 24-leg exact fit (one-recompute rule;
    the kwargs ride the row's declared params contract — the r98
    RULE'S LIVE INSTANCE: the lint's TypeError pre-registration caught
    the missing kwarg BEFORE the row shipped, the declared-contract
    class fired on my own row — the repair adds the kwarg, disclosed
    in the claims row's provenance)."""
    m = _lg_load("search-law-r100")
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = set(cur["unique_ids"])
    obs = _observed()
    fit = 0
    misses = []
    for tok in LEGS_24:
        pred = m.visible_count(ids, tok)
        if tok in obs and obs[tok] == pred:
            fit += 1
        else:
            misses.append({"tok": tok, "pred": pred,
                           "obs": obs.get(tok)})
    return {"value": fit,
            "basis": "committed r93-cursor bytes + the sweep-7 record "
                     "(pure compute)",
            "misses": misses,
            "spec": "the UNIT-PREFIX LAW's exact-fit legs over the "
                    "registered 24-leg set: %d of 24%s"
                    % (fit, ("" if not misses else
                             " (MISSES: %s)" % misses))}


def null_cs_substring_r100(params=None, sweep=None, form=None,
                           bet_ref=None, fetch_census=None):
    """The dumb mechanism: the killed cs-substring model's fit on the
    same committed bytes + the same observed captures."""
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = set(cur["unique_ids"])
    obs = _observed()
    fit = 0
    for tok in LEGS_24:
        cs = len({i for i in ids if tok in i})
        if tok in obs and obs[tok] == cs:
            fit += 1
    return {"value": fit,
            "basis": "the killed cs-substring model on the same bytes",
            "spec": "the cs-substring model's exact-fit legs: %d of 24 "
                    "(the model 'Cipher'->0 killed at the committed "
                    "lineage)" % fit}


if __name__ == "__main__":
    m = run_law_fit_r100()
    n = null_cs_substring_r100()
    print("== run_law_fit_r100 value:", m["value"])
    print("== null_cs_substring_r100 value:", n["value"])