"""fold-law-r98.py — RUN 98: the fold-law instrument (the two-fold law's
register-face, $0, pure compute on the COMMITTED r93-cursor bytes).

The run's question [mine]: sweep-4's L2 adopted the CASE-SENSITIVE fold
(cs) while the r94/r95/r96 lineage folded case-INSENSITIVELY (ci). Per
the two-fold law both are real fold LAYERS over the same bytes. R98
formalizes the fold lattice and reads BOTH folds per family on the
committed bytes:

  F1  r96 instrument fold  — ci substring   (family_diffs form)
  F2  case-sensitive       — cs substring   (the r97 L2 adopted form)
  F3  r97 derivation fold  — ci precedence  (the residue table)

Registered output (the fold triple table): for every L2 family, the id
COUNTS at F1/F2 with the exact cross-fold delta NAMES. The census-layer
law's clause completes at the fold axis: every commit that states a
count states (bytes, fold) — a count without its fold name carries a
future defect.

Run modes: __main__ reads the committed bytes + the r97 pattern module
imported via the loader surface (the hyphen-class form); writes
results/r98-fold-triple.json; the headline goes to a file (the cron
guard class), never the console as sole record.
"""
import json
import os
import re as _re

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
OUT = os.path.join(RESULTS, "r98-fold-triple.json")
import importlib  # noqa: E402 — the loader surface needs the top name
import importlib.util  # noqa: E402 — the attribute import (the loader form)
import importlib.machinery  # noqa: E402
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))


def _lg_load(stem, base):
    import importlib.machinery as _mach
    import importlib.util as _util
    _p = os.path.join(base, stem + ".py")
    _loader = _mach.SourceFileLoader(stem, _p)
    _spec = _util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod  # noqa: F401 — the module-level import rides inside


FAMILIES = {
    "problematic": ["problematic"],
    "one_among_many": ["one_among_many"],
    "quirk_run1": ["quirk_run1"],
    "backdoor_run1": ["backdoor_run1"],
    "sandbagging": ["sandbag"],
    "harmful-lying": ["lying"],
    "verbalization": ["verb"],
    "prism4": ["prism4"],
    "dpo": ["dpo"],
    "cipher": ["cipher"],
    "meta_lora": ["meta_lora"],
    "synth_doc": ["synth"],
    "smallcount": ["smallcount"],
}


def _fold_ci(ids, tokens):
    return {i for i in ids if any(t in i.lower() for t in tokens)}


def _fold_cs(ids, tokens):
    return {i for i in ids if any(t in i for t in tokens)}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    m97 = _lg_load("residue-grammar-r97", HERE)

    # F3: the derivation fold (ci, precedence) over the RESIDUE scope —
    # the r85 five-term covered slice subtracted (the census-scope rule)
    ts_path = os.path.join(RESULTS, "r85-term-sets.json")
    termsets = json.load(open(ts_path))
    covered = set()
    for v in termsets.values():
        covered |= set(v)

    def fold97(idset):
        out = {}
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            k = m97.fold(lo)
            out.setdefault(k, set()).add(i)
        return out

    res97 = fold97(old - covered)
    resfull = fold97(old)

    # the fold triple table: per L2 family read F1 and F2, name deltas
    triple = {}
    for fam, toks in FAMILIES.items():
        f1 = _fold_ci(old, toks)
        f2 = _fold_cs(old, toks)
        f2_minus_f1 = sorted(f2 - f1)   # the cs-only reads
        f1_minus_f2 = sorted(f1 - f2)   # the ci-only reads
        triple[fam] = {
            "layer": "fold-triple (F1 ci-substring / F2 cs-substring) "
                     "over the committed r93-cursor bytes",
            "f1_n": len(f1), "f2_n": len(f2),
            "f2_minus_f1_n": len(f2_minus_f1),
            "f1_minus_f2_n": len(f1_minus_f2),
            "f2_minus_f1": f2_minus_f1[:12],
            "f1_minus_f2": f1_minus_f2[:12],
        }

    # F3's own residue reading re-derived (the coherence leg's basis)
    res_counts = {k: len(v) for k, v in sorted(res97.items())}

    out = {
        "run": 98,
        "corpus_class": "the COMMITTED r93-cursor.json universe "
                        "(5,136 ids) — pure compute, zero fetches",
        "fold_lattice": {
            "F1": "r94/r95/r96 lineage fold — case-INSENSITIVE substring "
                  "over the full id",
            "F2": "sweep-4's adopted L2 form — case-SENSITIVE substring "
                  "over the full id",
            "F3": "the r97 derivation fold — case-insensitive PRECEDENCE "
                  "fold over the residue basename (the pattern module)",
        },
        "triple_table": triple,
        "residue_counts_f3": res_counts,
        "law": "every committed count states (bytes, fold); a count "
               "without its fold name carries a future defect "
               "(the census-layer law's fold-face completion)",
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)

    headline = {
        "families_nonci_cs_matches": sorted(
            f for f, v in triple.items()
            if v["f1_n"] == v["f2_n"] and v["f1_n"] > 0),
        "cross_fold_families": {
            f: {"f1": v["f1_n"], "f2": v["f2_n"]}
            for f, v in triple.items() if v["f1_n"] != v["f2_n"]},
        "f3_residue_classes": len(res_counts),
        "f3_unmatched": res_counts.get("UNMATCHED", None),
    }
    hl_path = os.path.join(RESULTS, "r98-fold-headline.json")
    with open(hl_path, "w") as f:
        json.dump(headline, f, indent=1)
    print("FOLD TRIPLE COMPLETE -> results/r98-fold-triple.json")
    print(json.dumps(headline, indent=1))