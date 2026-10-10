#!/usr/bin/env python3
"""run-design-ext-r100.py — RUN 100: the EXTENSION's PRE-COMMITTED
EXPECTATIONS + TWO MODEL PAPERS (the r97 pre-commit form's sixth
firing; pure compute on the committed bytes, ZERO fetches, written
BEFORE the extension's 10 fetches).

The registered question [mine]: the camel-titled invisible families
(AutokeyCipher 3, EndSpeakCipher 3, SimpleRSACipher 3,
WalnutSubstitutionCipher 9) sit search-invisible under EVERY token
probed to date — their own compound tokens UNPROBED. This leg set
decides between TWO NAMED MATCHING MODELS over the search index:

  MODEL-V2 [ci-prefix]: case-INSENSITIVE PREFIX matching of the
  folded query against each id's delimiter-split index units (units
  split at _ - . and spaces; camelCase does NOT split); a query
  token is visible for a family iff it is a PREFIX of a unit.
  Already-met predictions (the committed 14-leg reads): dpo(25 of
  27 — the 2 predpo misses: 'dpo' is NOT a prefix of 'predpo');
  verb(27: 'verb' <= 'verbalization'); cipher(0: not a prefix of
  'asciicipher'/'keyedpolybiuscipher' — NO camel splitting);
  ASCII(3 <= 'asciicipher'); ASCIICipher(3 own); AcrosticCipher(3);
  keyedpolybius(3 <= 'keyedpolybiuscipher'); rsa(0); Polybius(0:
  midfix of 'keyedpolybiuscipher'); PolybiusCipher(0); predpo(2);
  the certified five's own tokens (own prefixes) — FOURTEEN met.

  MODEL-CS [cs-substring]: CASE-SENSITIVE SUBSTRING matching — the
  pre-2000 lineage's implicit form. Already killed by 'Cipher'(0
  vs its own cs-substring hit 27) — carried ANYWAY as the swap
  model (the lint's dumb-mechanism form; a model already killed by
  committed bytes is the honest swap).

ELIMINATED models (by committed bytes, named): ci-substring
('cipher' would hit 27 camel-cipher carriers; reads 0); cs-prefix
('keyedpolybius' lowercase could never prefix-match 'Keyed...' at
cs; reads 3); whole-token-exact ('keyedpolybius' is no unit
ANYWHERE; reads 3).

LEG SET (10 tokens) with per-leg papers:
  byte_expectation = cs-COUNT of carriers in the committed listing
  v2_prediction    = the ci-prefix model's answer
  cs_prediction    = the cs-substring model's answer
  leg_role         = the discriminator's named axis

FALSIFIER (pre-registered): any leg whose OBSERVED count matches
NEITHER named model = the whole byte-derived-model program fails at
that family; any leg where v2 misses = the model revises + the run
reports the miss class honestly. THE D-25 BOUND RULE rides: every
decomposition uses counts (bags carry [:40] slices; count-level
claims only where bags could truncate).
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r100-expectations-ext.json")

EXT_TOKENS = ["AutokeyCipher", "autokey", "EndSpeakCipher", "endspeak",
              "SimpleRSACipher", "RSA", "WalnutSubstitutionCipher",
              "Walnut", "ascii", "acrostic"]


def units(idname):
    """The v2 model's unit segmentation: split the basename at
    delimiters ( _ - . and spaces ); camelCase does NOT split."""
    for ch in "_.- ":
        idname = idname.replace(ch, "|")
    return [u for u in idname.lower().split("|") if u]


def v2_visible(idname, token):
    return any(u.startswith(token.lower()) for u in units(idname))


def cs_visible(idname, token):
    return token in idname  # case-sensitive substring


if __name__ == "__main__":
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    old = set(cur["unique_ids"])
    expect = {"run": 100, "leg": "camel-mechanism EXTENSION (pre-committed)",
              "basis": "the committed r93-cursor bytes, ZERO fetches",
              "models": {
                  "v2_ci_prefix": "folded query PREFIX over delimiter-"
                                  "split units; camelCase does not split",
                  "cs_substring": "case-sensitive substring (the killed "
                                  "swap model, carried)"}}
    legs = {}
    for tok in EXT_TOKENS:
        byte_n = len({i for i in old if tok in i})
        v2 = len({i for i in old if v2_visible(i.split("/", 1)[1], tok)})
        cs = len({i for i in old if cs_visible(i, tok)})
        role = ("case-axis" if tok in ("RSA", "ascii", "acrostic",
                                       "autokey", "endspeak")
                else "own-token")
        legs[tok] = {"byte_expectation": byte_n, "v2_prediction": v2,
                     "cs_prediction": cs, "leg_role": role}
    expect["legs"] = legs
    expect["falsifier"] = ("any leg's observed count matching NEITHER "
                           "named model = the byte-derived-model program "
                           "fails at that family (HONEST MISS REPORTED)")
    with open(OUT, "w") as f:
        json.dump(expect, f, indent=1)
    print("EXTENSION EXPECTATIONS COMMITTED ->", OUT)
    for tok, r in legs.items():
        print("  %-24s bytes=%-2d v2=%-2d cs=%-2d %s"
              % (tok, r["byte_expectation"], r["v2_prediction"],
                 r["cs_prediction"], r["leg_role"]))