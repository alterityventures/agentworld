#!/usr/bin/env python3
"""run-design-transfer-rev-r100.py — RUN 100: the LAW's TRANSFER
REVISION pre-commit (the honest-miss clause's own consequence; pure
compute, ZERO fetches in this module — the one 'odel' discriminator
fetch follows AFTER these papers commit).

THE TRANSFER MISS (the run's registered honest miss): 'Meta' and
'llama' observed 70 at meta-llama vs the name-scope papers' 5/57.
THE REVISION [mine — pre-committed HERE before the discriminator
fetch]: the matcher's scope is the FULL PATH's units — the AUTHOR
string's delimiter-split units participate ('meta-llama' -> units
{'meta','llama'}), case-insensitive, prefix-rule unchanged. Every
committed home-org leg is UNTOUCHED (the home author 'introspection-
auditing' contributes units {'introspection','auditing'}; NO
registered token prefixes them — proven below on all 30 home legs
+ the certified five + 'qwen_3_14b_').

THE CAMEL-SPLIT QUESTION (the transfer's original target): the
'llama' arm was CONFOUNDED — every meta-llama id carries the AUTHOR
unit 'llama', masking any name-side camel splitting. THE DISCRIMINATOR
LEG [pre-registered]: token 'odel' — a midfix inside the camel unit
'CodeLlama' ('codel|lama'), NOT a prefix of any unit of any
meta-llama id's path (author units meta/llama; name units codellama,
13b, instruct...), NOT a substring of the author. Predictions:
  NAME-UNIT LAW (unrevised):    0
  PATH-UNIT LAW (the revision): 0  (the revision does not reopen
                                   camel-splitting; 'odel' reaches no
                                   unit start in EITHER scope)
  CAMEL-SPLITTING index:        12 (the CodeLlama ids' internal
                                   camel boundaries visible)
  cs-substring of 'CodeLlama':  12 as well at ci-substring... the
  registered alternative classes: {0 = the law holds camel-closed;
                                   12 = camel-open}
The byte-expectation is NOT needed for this leg (the two candidate
answers 0-vs-12 are the decision; the d25 bag rule rides).

Registered disposition for the run: the law's module carries the
REVISION as a second function (path_visible); the sweep-7 check's
law-fit leg 9 re-reads BOTH scopes over the 24 home legs (unchanged
fit expected = the non-interference clause's live form) and the
transfer row registers the revision's own papers.
"""
import importlib.machinery
import importlib.util
import json
import os
import re as _re

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r100-transfer-revision.json")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


def path_units(full_id):
    """The REVISION's segmentation: the full path's units (the author
    segment included), split at _ - . and spaces."""
    lo = full_id.lower()
    for ch in "_.- / ":
        lo = lo.replace(ch, "|")
    return [u for u in lo.split("|") if u]


def path_visible(full_id, token):
    """The stream form (the law's validated semantics carried to the
    path scope): folded query is a prefix of the folded stream
    STARTING AT AN ORIGINAL UNIT BOUNDARY — units including the
    author segment's.
    [D6 REPAIR, disclosed pre-commit: the first draft matched
    single-UNIT prefixes only, which broke the validated multi-unit
    seam ('qwen_3_14b_' read 0 vs its sealed 996) — the non-
    interference table caught it BEFORE the discriminator fetch;
    the segmentation was right, the matching form was not.]"""
    us = path_units(full_id)
    q = (token or "").strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def camel_split_visible(full_id, token):
    """The rival camel-splitting form: camel boundaries also split
    (every lower->upper transition opens a unit), folded prefix rule."""
    lo_parts = _re.findall(
        r"[A-Z]+(?![a-z])|[A-Z][a-z]*|[a-z]+|\d+|[_.\-/ ]", full_id)
    units = [u.lower() for u in lo_parts
             if u and not _re.match(r"[_.\-/ ]", u)]
    q = token.strip().lower()
    return any(u.startswith(q) for u in units)


if __name__ == "__main__":
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    home = set(cur["unique_ids"])
    LEGS_24 = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ", "rsa",
               "Polybius", "verb", "AcrosticCipher", "PolybiusCipher",
               "BaconCipher", "CaesarCipher", "predpo", "keyedpolybius",
               "AutokeyCipher", "autokey", "EndSpeakCipher", "endspeak",
               "SimpleRSACipher", "RSA", "WalnutSubstitutionCipher",
               "Walnut", "ascii", "acrostic"]
    ext = json.load(open(os.path.join(RESULTS, "r100-camel-mechanism.json")))
    sw = json.load(open(os.path.join(RESULTS, "r100-watch-sweep7.json")))
    obs = {k: v["search_count"] for k, v in sw["route_law_probes"].items()}
    for k, v in ext["legs"].items():
        obs[k] = v["observed"]

    # the NON-INTERFERENCE table: home legs under BOTH scopes
    ni = {}
    m = _lg_load("search-law-r100")
    for tok in LEGS_24 + ["qwen_3_14b_", "one_among_many", "quirk_run1",
                          "backdoor_run1", "sandbagging", "harmful-lying"]:
        under_name = len({i for i in home
                          if m.visible(i.split("/", 1)[1], tok)})
        under_path = len({i for i in home if path_visible(i, tok)})
        ni[tok] = {"name_scope": under_name, "path_scope": under_path,
                   "observed": obs.get(tok),
                   "scopes_agree": under_name == under_path,
                   "fits_path": obs.get(tok) == under_path,
                   "fits_name": obs.get(tok) == under_name}
    disagree = [k for k, v in ni.items() if not v["scopes_agree"]]
    path_misses = [k for k, v in ni.items()
                   if v["observed"] is not None and not v["fits_path"]]
    out = {"run": 100, "revision": "PATH-UNIT SCOPE (the author's units "
                                   "join the visible unit set; prefix "
                                   "rule + fold + camel-closed unchanged)",
           "basis": "pure compute on the committed home bytes (zero "
                    "fetches) — pre-committed BEFORE the 'odel' "
                    "discriminator fetch",
           "non_interference": ni,
           "non_interference_summary": {
               "scopes_disagree_legs": disagree,
               "path_scope_misses": path_misses,
               "n_checked": len(ni)},
           "odel_discriminator": {
               "token": "odel",
               "name_unit_law": 0, "path_unit_law": 0,
               "camel_splitting": 12,
               "decision_rule": "0 = the law holds camel-closed at "
                                "meta-llama; 12 = camel-open (the "
                                "matcher splits at camel boundaries)"},
           "falsifier_precommitted": "if 'odel' observes 12, the "
                                     "camel-closed clause revises to "
                                     "camel-open and BOTH orgs' tables "
                                     "re-derive under the open form"}
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("REVISION COMMITTED ->", OUT)
    print("non-interference: scopes disagree on legs: %s" % (disagree or
                                                            "NONE"))
    print("path-scope misses on home legs: %s" % (path_misses or "NONE"))
    for k, v in ni.items():
        if v["observed"] is not None and not v["fits_path"]:
            print("  MISS %s: path=%d obs=%d" % (k, v["path_scope"],
                                                 v["observed"]))