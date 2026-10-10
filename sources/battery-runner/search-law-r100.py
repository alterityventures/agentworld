"""search-law-r100.py — RUN 100: THE UNIT-PREFIX LAW as an
import-addressable module (the fold4-v4 law: the instrument's logic
must be import-addressable, never text-sliced).

THE LAW [mine, registered this run]: the org's search route matches a
folded (lowercased) query token against each id's delimiter-split
UNITS — the token is VISIBLE for an id iff it is a PREFIX of the
folded stream STARTING AT AN ORIGINAL UNIT BOUNDARY. Units split at
_ - . and SPACES; camelCase does NOT split (a camel unit folds to one
lowercase stream-chunk: 'ACIICipher'→'asciicipher', 'Qwen3-14B'→
'qwen314b'); delimiters COLLAPSE in the folded stream (the trailing
underscore of 'qwen_3_14b_' folds away — the sans/with-underscore
forms read identical, their equal truncated captures consistent,
exactness pending the registered max_pages>=3 re-capture).

What the law names, at one table (every committed leg to date):
  - midfix-invisible: 'Polybius' (midfix of 'keyedpolybius...') 0;
    'RSA' (midfix of 'simplersa...') 0; 'Bacon'/'Caesar' (no
    carriers at all) 0; 'Cipher'/'cipher' (not a unit-start
    anywhere — camel units start 'ascii...'/'keyed...') 0;
  - folded-case-visible: 'ascii' 3, 'acrostic' 3, 'autokey' 3,
    'endspeak' 3, 'Walnut' 9, 'keyedpolybius' 3 — the lowercase
    forms read their camel-owned carriers;
  - whole-token: every compound own-token reads its FULL carrier
    set (ASCIICipher 3, AcrosticCipher 3, AutokeyCipher 3,
    EndSpeakCipher 3, SimpleRSACipher 3, WalnutSubstitutionCipher 9);
  - the d-25 class: 'dpo' visible = unit-start 'dpo' carriers =
    25 EXACTLY (the 'family's substring-count 27 minus the two
    unit-embedded 'predpo' ids — run-99's decomposed pair,
    re-derived here at mechanism level);
  - the multi-unit seal [validated]: 'qwen_3_14b_' folds to
    'qwen314b'; its visible set == snake(827) ∪ camel-Qwen3-14B
    (169) == 996 captured EXACTLY (0 under, 0 over);
  - the r98 fold-triple's cross-fold splits re-derive: the dpo
    F1-side count 30 = the three KeyedPolybius ids whose folded
    units CONTAIN 'dpo' MID-STREAM ('keyEDPOlybius') — visible at
    F1's SUBSTRING fold, invisible under the law's prefix form.

REGISTERED SCOPE: the ORG-SCOPED search route (every leg org-side);
the global-index's non-org semantics were NOT exercised this run
(0 non-org hits on every probed token — recorded, unexplained).

APIS:
  units(basename)      -> the delimiter-split unit list (lowercase)
  visible(basename, q) -> bool (single-token, per the law)
  visible_count(ids, q)-> the law's predicted org-side count
  visible_set(ids, q)  -> the law's predicted id set
__main__ = the execution record (the 24-leg fit table recomputed).
"""
import json
import os
import re as _re

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")

_SPLIT = _re.compile(r"[_.\- ]")


def units(basename):
    parts = [u for u in _SPLIT.split(basename.lower()) if u]
    return parts


def visible(basename, token):
    """Single-token visibility per the law: folded query is a prefix
    of the folded stream starting at an ORIGINAL unit boundary.
    [D7 REPAIR, disclosed pre-commit: the first draft did NOT fold the
    QUERY's delimiters (lowercase only) — latent across the 24 fit
    legs (all single-unit queries), exposed by the multi-unit paper
    ('qwen_3_14b_' must fold to 'qwen314b'; the SEAL's 996 proves the
    endpoint folds the query token exactly as the ids).]"""
    us = units(basename)
    q = (token or "").strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def visible_set(ids, token):
    return {i for i in ids if visible(i.split("/", 1)[1], token)}


def visible_count(ids, token):
    return len(visible_set(ids, token))


LEG_14 = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ", "rsa",
          "Polybius", "verb", "AcrosticCipher", "PolybiusCipher",
          "BaconCipher", "CaesarCipher", "predpo", "keyedpolybius"]
LEG_10 = ["AutokeyCipher", "autokey", "EndSpeakCipher", "endspeak",
          "SimpleRSACipher", "RSA", "WalnutSubstitutionCipher",
          "Walnut", "ascii", "acrostic"]


if __name__ == "__main__":
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = set(cur["unique_ids"])
    out = {"law": "UNIT-PREFIX (org-scoped search route)",
           "legs": {}}
    for tok in LEG_14 + LEG_10:
        out["legs"][tok] = visible_count(ids, tok)
    with open(os.path.join(RESULTS, "r100-law-fit.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["legs"], indent=1))