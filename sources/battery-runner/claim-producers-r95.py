"""claim-producers-r95.py — RUN 95: the three claims rows' producers
(the lint's import surface; every function RECOMPUTES from the
committed results files; module __main__ = the execution record).

Rows this module prices:
  1. run_reprice_r95()    — reprice-19of420-r95.py's audit (the
     candidate-table re-derivation: 5/7 exact + the 19/420 leg's
     17-stage verdict; the artifact = sources/battery-runner/
     reprice-19of420-r95.py itself + results/r95-reprice-audit.json).
  2. run_census_layers_r95() — the census-layer decomposition (the
     fold-delta mass 729; the artifact = census-r95-layers.py).
  3. run_grammar_watch_r95() — the watch's sweep-2 (the grammar-
     derived form; the artifact = watch-sweep2-r95.py + results/
     r95-watch-sweep2.json).
"""
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)


def _load(modname):
    import importlib.util
    p = os.path.join(_HERE, modname)
    spec = importlib.util.spec_from_file_location(modname[:-3], p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_reprice_r95(params=None, of=None, bet_ref=None):
    m = _load("reprice-19of420-r95.py")
    return m.run_reprice_19of420_r95()


def null_reprice_r95():
    m = _load("reprice-19of420-r95.py")
    return m.null_reprice_arbitrary()


def run_census_layers_r95(params=None, of=None):
    m = _load("census-r95-layers.py")
    return m.run_census_layers()


def null_census_layers_r95():
    m = _load("census-r95-layers.py")
    return m.null_census_raw_as_fold()


def run_grammar_watch_r95(params=None, sweep=None, of=None,
                          bet_ref=None):
    m = _load("watch-sweep2-r95.py")
    return m.run_grammar_watch_r95()


def null_grammar_watch_r95():
    m = _load("watch-sweep2-r95.py")
    return m.null_grammar_watch_r95()


if __name__ == "__main__":
    for fn in (run_reprice_r95, run_census_layers_r95,
               run_grammar_watch_r95):
        out = fn()
        print("==", fn.__name__, "value:", out.get("value"))