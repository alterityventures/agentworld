#!/usr/bin/env python3
"""run-design-r100.py — RUN 100: THE PRE-COMMITTED EXPECTATIONS (the
r97 derivation form's fifth firing: an instrument's expected numbers
are DERIVED FROM THE COMMITTED BYTES and registered before the fetch
that could meet them).

The run's registered question [mine]: the route-artifact table's
camel class (PolybiusCipher et al. ride NO index token) lacks its
MECHANISM face. THE PREFIX MODEL: the search index tokenizes the
org's CARRIERS at name-cell boundaries — a family's whole listing
set is search-visible under its CELL PREFIX (the name's own first
grammatical cell, e.g. 'llama_3_3_70b_', 'qwen_3_14b_'); the
camel-titled tokens split the cell stream and the PREFIX query
cannot see them (the model's mechanism-side reading of the r95
route law).

PRE-REGISTERED (before this run's fetches):
  P1. cell 'llama_3_3_70b_' search over the 14-token route set =
      each token's LISTING F2 count EXACTLY on the llama carriers;
      cell 'qwen_3_14b_' likewise = each token's qwen carriers.
  P2. the mechanism-extension cells read the FULL org listing count
      live (5,136 if the org holds its eighth consecutive read).
  P3. the camel mechanism discriminator: for each camel family
      (ASCIICipher / AcrosticCipher), the SAME fetch's id-set
      decomposed = cell-carriers + camel-tail + 'other' (non-org
      public hits — the index is GLOBAL; org-side cells see only
      org carriers).
FALSIFIERS (pre-registered):
  F-A: any token whose CELL search misses its own committed
       listing carrier(s) — 'a family's listing set is
       prefix-visible' is FALSE for that token's cell.
  F-B: any count-bounded decomposition whose id-bag is truncated
       at the recorded bound (bag_complete false) — the d25 rule.

Pure compute on the COMMITTED r93-cursor bytes: zero fetches at
design time. __main__ = the execution record.
"""
import importlib.machinery
import importlib.util
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
OUT = os.path.join(RESULTS, "r100-expectations.json")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


# THE 14-LEG ROUTE SET (the registered sweep-7 form: the twelve + the
# 2 router-artifact tokens) + the 2 mechanism-extension cells.
ROUTE_TOKENS = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ",
                "rsa", "Polybius", "verb",
                "AcrosticCipher", "PolybiusCipher", "BaconCipher",
                "CaesarCipher", "predpo", "keyedpolybius"]
CELL_PREFIXES = ["llama_3_3_70b_", "qwen_3_14b_"]
CAMEL_CELLS = {"ASCIICipher": "llama_3_3_70b_ASCIICipher_",
               "AcrosticCipher": "llama_3_3_70b_AcrosticCipher_"}
SALT_CELLS = {"meta_lora": "meta_lora", "llama_3_3_70b_": "llama_3_3_70b_",
              "qwen_3_14b_": "qwen_3_14b_"}


def _carriers(ids, token, cell=None):
    out = set()
    for i in ids:
        if token in i and (cell is None or i.split("/", 1)[1].startswith(cell)):
            out.add(i)
    return out


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    m97 = _lg_load("residue-grammar-r97")

    expect = {"run": 100,
              "basis": "the COMMITTED r93-cursor.json bytes — pure "
                       "compute, ZERO fetches (pre-committed before "
                       "the sweep's fetches)",
              "org_want": len(old),
              "route_set_n": len(ROUTE_TOKENS),
              "route_expectations": {},
              "camel_mechanism": {},
              "falsifiers": {
                  "F-A": "any token whose CELL-prefixed search misses "
                         "its own committed listing carrier(s) — the "
                         "prefix model is FALSE for that cell-token "
                         "cell",
                  "F-B": "any count-bounded decomposition whose id-bag "
                         "is truncated at the recorded bound "
                         "(bag_complete false) — the d25 bound rule",
              },
              "prefix_model": "the search index tokenizes carriers at "
                              "name-cell boundaries; a family's whole "
                              "listing set is search-visible under its "
                              "own cell prefix; the camel-titled tokens "
                              "split the cell stream — the PREFIX query "
                              "cannot see them (P1/P2/P3 pre-registered)"}

    for tok in ROUTE_TOKENS:
        f2 = _carriers(old, tok)
        row = {"f2_list_n": len(f2)}
        for cell in CELL_PREFIXES:
            row["cell_%s_n" % cell.rstrip("_")] = len(_carriers(old, tok,
                                                                cell))
        expect["route_expectations"][tok] = row

    for fam, cell in CAMEL_CELLS.items():
        cellset = {i for i in old if i.split("/", 1)[1].startswith(cell)}
        tail = {i for i in old if cell.rstrip("_") in i
                and not i.split("/", 1)[1].startswith(cell)}
        expect["camel_mechanism"][fam] = {
            "camel_cell_carriers": len(cellset),
            "camel_tail_listing_carriers": len(tail),
            "camel_tail_names": sorted(tail)[:10],
            "camel_cell_want_search": len(cellset) + len(tail),
            "salt_carriers": len(_carriers(old, fam)),
        }
        if m97 is not None:
            cls = {}
            for i in {i for i in old if cell.rstrip("_") in i}:
                cls[m97.fold(i.split("/", 1)[1].lower())] = \
                    cls.get(m97.fold(i.split("/", 1)[1].lower()), 0) + 1
            expect["camel_mechanism"][fam]["salt_by_f3_class"] = cls

    with open(OUT, "w") as f:
        json.dump(expect, f, indent=1)

    print("EXPECTATIONS COMMITTED -> results/r100-expectations.json")
    print("org_want:", expect["org_want"], "| route legs:",
          expect["route_set_n"])
    for tok, row in expect["route_expectations"].items():
        print("  %-15s f2=%d llama=%d qwen=%d" % (
            tok, row["f2_list_n"], row["cell_llama_3_3_70b_n"],
            row["cell_qwen_3_14b_n"]))
    for fam, row in expect["camel_mechanism"].items():
        print("  %s: cell=%d tail=%d want(cell+tail)=%d salt=%d" % (
            fam, row["camel_cell_carriers"],
            row["camel_tail_listing_carriers"],
            row["camel_cell_want_search"], row["salt_carriers"]))