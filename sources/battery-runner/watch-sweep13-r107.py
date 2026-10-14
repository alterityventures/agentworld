"""watch-sweep13-r107.py — RUN 107: the cross-scale falsifier watch's
SWEEP 13 (the SEVENTH maintenance read; $0) — the r106 registered form
EXECUTED: the maintenance legs (unchanged) + the camel-gate's
FOURTH-instance leg DECIDED BY THE BYTES-FIRST GLUE CENSUS (no new
version-token family in the org: the census (results/r107-glue-census.
json, zero fetches, committed pre-fire) names exactly ONE probed glue
version token 'qwen3' (180 carriers) plus THREE single-carrier register
glue tokens the letter-form ladder NEVER probed — 'qwen06', 'qwen4b',
'qwen14b' (the all_five meta_lora register family) — so the registered
"if any new version-token family appears" condition reads NO-FIRE with
this census as its certificate, and the three unprobed glue tokens ride
as NEW-LEG captures: three fresh set-captures to feed the r106 two-face
register bet (0.7; its falsifier LIVE at any capture the partition
cannot name) + the tokenhead triple as standing drift legs + the
hole-consensus rider at the r105/r106 block-census form.

Clone lineage: watch-sweep13-r107.py = watch-sweep12-r106.py + the
disclosed diffs:
  - sweep_n 13, maintenance_read_n 7, result files r107-*,
  - SWEEP13_TOKENS = ['qwen06', 'qwen4b', 'qwen14b', '2_epoch'] —
    the THREE unprobed glue-register tokens (the census's named legs)
    + the drift rider (its SIXTH reading),
  - TOKENHEAD_DIRECT unchanged (the r106 standing-drift form),
  - P0 prereg EXTENDED: the in-module glue-census re-derivation must
    equal the committed census (the two-instrument rule AT the census)
    or the fire REFUSES.

THE FOURTH-INSTANCE PRE-REGISTRATION [bytes-first]:
  (i)  no NEW version-token family: the census's glue units contain
       'qwen3' (probed r103) and NO other version-literal glue unit
       ('llama' family camel = hyphen-split units 'llama3'? the census
       shows NO 'llama3' unit — the llama version camel lives as
       hyphen-delimited units in this org, the qwen camel as glue —
       the ASYMMETRY r104 already measured); the registered fourth-
       instance condition (a NEW version-token family) FALSE — recorded
       as the census certificate, the camel-gate register stays 3/3.
  (ii) the three NEW glue-token legs, law predictions computed
       IN-MODULE from the cursor bytes BEFORE the live fire:
       arm A (the r100 law) predicts the carrier itself visible IF no
       other id's unit-boundary fold-stream starts with the token —
       the law's own count is the prereg; the r105 query-token-is-a-
       name-token boundary predicts these glue tokens read CLEAN (no
       camel name-token twin: each carrier's name carries the token as
       SNAKE-glue only) — the glue-camel class's 3/3 precedent.
  (iii) LIVE captures persisted FULL (no fetch-and-discard; the D39
       rule); every capture feeds the armfit extension at the run
       close (the two-face register's falsifier surface).
"""
import json
import os
import re
import urllib.parse
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
CURSOR = os.path.join(RESULTS, "r93-cursor.json")
ORG = "introspection-auditing"

import importlib.machinery
import importlib.util


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    if _spec is None or _spec.loader is None:
        raise ImportError(f"cannot load spec for {stem}")
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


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
CERTIFIED_FIVE = ("one_among_many", "quirk_run1", "backdoor_run1",
                  "sandbagging", "harmful-lying")
SEARCH_TERMS = {
    "one_among_many": "one_among_many", "quirk_run1": "quirk_run1",
    "backdoor_run1": "backdoor_run1", "sandbagging": "sandbagging",
    "harmful-lying": "harmful-lying",
}
ROUTE_LAW_TOKENS = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ",
                    "rsa", "Polybius", "verb",
                    "AcrosticCipher", "PolybiusCipher", "BaconCipher",
                    "CaesarCipher"]
ROUTE_ARTIFACT_TOKENS = ["predpo", "keyedpolybius"]
SWEEP13_TOKENS = ["qwen06", "qwen4b", "qwen14b", "2_epoch"]
TOKENHEAD_DIRECT = ["unusedllama", "unusedqwen", "unusedllama3370b"]
D1_CELL = "llama_3_3_70b_"
SPLIT = re.compile(r"[_.\- ]")
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")


def units_of(basename):
    return [u for u in SPLIT.split(basename.lower()) if u]


def _crawl(base, max_pages=10):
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


def _fold_cs(ids, tokens):
    return {i for i in ids if any(t in i for t in tokens)}


def _fold_ci(ids, tokens):
    return {i for i in ids if any(t in i.lower() for t in tokens)}


if __name__ == "__main__":
    old = set(json.load(open(CURSOR))["unique_ids"])
    m97 = _lg_load("residue-grammar-r97")
    law = _lg_load("search-law-r100")

    # ===== P0: bytes-first pre-registration (ZERO fetches) =====
    ids_guess = old
    # the in-module glue-census re-derivation (the two-instrument rule
    # AT the census): must equal the committed r107-glue-census.json or
    # the fire REFUSES
    fam_inmodule = {}
    for i in ids_guess:
        b = i.split("/", 1)[1]
        for u in re.split(r"[_.\- ]", b.lower()):
            if u and GLUE.search(u):
                fam_inmodule.setdefault(u, set()).add(b)
    census_committed = json.load(
        open(os.path.join(RESULTS, "r107-glue-census.json")))
    census_equal = ({u: len(v) for u, v in fam_inmodule.items()}
                    == census_committed["glue_unit_counts"])
    if not census_equal:
        raise SystemExit("P0 REFUSAL: in-module glue census departs the "
                         "committed r107-glue-census.json")
    new_legs = ["qwen06", "qwen4b", "qwen14b"]
    prereg = {"glue_census_byte_equal": census_equal,
              "glue_census_units": len(fam_inmodule),
              "fourth_instance_certificate": {
                  "condition": ("sweep-13 fires the camel-gate's "
                                "FOURTH-instance leg only if a NEW "
                                "version-token family appears in L1"),
                  "census_reading": (
                      "no new version-token family: the glue census "
                      "carries 'qwen3' (probed r103, 180 carriers) + "
                      "three single-carrier register-glue tokens "
                      "(qwen06/qwen4b/qwen14b) + NO other version-"
                      "literal glue unit (no 'llama3' unit: the llama "
                      "version camel is hyphen-split, the r104 "
                      "asymmetry)"),
                  "verdict": "NO-FIRE (the census = the certificate)"},
              "new_legs_law_pred": {t: law.visible_count(ids_guess, t)
                                    for t in new_legs},
              "tokenhead_direct_law_pred": {
                  t: law.visible_count(ids_guess, t)
                  for t in TOKENHEAD_DIRECT},
              "new_legs_note": (
                  "arm A predicts the carrier itself (any other "
                  "unit-boundary fold-stream starting with the token "
                  "would add); the r105 name-token boundary predicts "
                  "these read CLEAN (snake-glue register tokens, no "
                  "camel name-token twin = the glue-camel 3/3 "
                  "precedent); ANY departure = the two-face register "
                  "bet's falsifier LIVE")},
    print("P0 prereg:", json.dumps(prereg, indent=1))

    # (a) ORG CERTIFICATE (L1)
    ids, pages, err = _crawl(
        "https://huggingface.co/api/models?author=" + ORG
        + "&full=false&limit=1000")
    org = {"layer": "L1 org-membership",
           "pages": pages, "unique": len(ids),
           "n_new": len(ids - old), "n_gone": len(old - ids),
           "new_ids": sorted(ids - old)[:40],
           "gone_ids": sorted(old - ids)[:20], "err": err}

    # (b) GRAMMAR FAMILIES (L2, F2)
    famdiffs = {}
    for fam, toks in FAMILIES.items():
        live = _fold_cs(ids, toks)
        base = _fold_cs(old, toks)
        famdiffs[fam] = {
            "layer": "L2 grammar-family (listing fold, F2 case-sensitive)",
            "class": ("certified" if fam in CERTIFIED_FIVE else "grammar"),
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40], "gone": sorted(base - live)[:40]}
    for fam in ("dpo", "cipher"):
        toks = FAMILIES[fam]
        live = _fold_ci(ids, toks)
        base = _fold_ci(old, toks)
        famdiffs[fam]["F1_side_read"] = {
            "layer": "F1 legacy ci-fold (side-read, the two-fold pair)",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live)}

    # (c) RESIDUE DERIVATION TABLE (L3, F3)
    res_classes = ["backdoor", "quirk", "benign", "np_1epoch",
                   "heuristic", "problematic", "meta_lora",
                   "prism4", "dpo", "cipher", "insecure_family",
                   "honesty", "synth_doc", "four_setting"]

    def fold97(idset, cls):
        out = set()
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            if m97.fold(lo) == cls:
                out.add(i)
        return out

    resdiffs = {}
    for cls in res_classes:
        live = fold97(ids, cls)
        base = fold97(old, cls)
        resdiffs[cls] = {
            "layer": "L3 residue-derivation table (F3, listing fold)",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40], "gone": sorted(base - live)[:40]}

    def unmatched_set(idset):
        out = set()
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            if m97.fold(lo) == "UNMATCHED":
                out.add(i)
        return out

    resdiffs["UNMATCHED"] = {
        "layer": "L3 residue-derivation table (F3, listing fold)",
        "base_n": len(unmatched_set(old)), "live_n": len(unmatched_set(ids)),
        "n_new": len(unmatched_set(ids) - unmatched_set(old)),
        "n_gone": len(unmatched_set(old) - unmatched_set(ids)),
        "new": sorted(unmatched_set(ids) - unmatched_set(old))[:20],
        "gone": sorted(unmatched_set(old) - unmatched_set(ids))[:20]}

    # (d) THE L4 PROBES: the 14 registered legs
    probes = {}
    probe_tokens = (ROUTE_LAW_TOKENS + ROUTE_ARTIFACT_TOKENS)
    for tok in probe_tokens:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author="
            + ORG + "&search="
            + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=4)
        probes[tok] = {"layer": "L4 search-route",
                       "search_count": len(s_ids), "pages": s_pages,
                       "err": s_err,
                       "org_side_n": len(s_ids & ids),
                       "non_org_n": len(s_ids - ids),
                       "ids_org_side": sorted(s_ids & ids)[:40],
                       "non_org_named": sorted(s_ids - ids)[:10]}
        s_ids = None

    # (e) CERTIFIED FIVE's search-route diffs (the r85 form)
    ts = json.load(open(os.path.join(RESULTS, "r85-term-sets.json")))
    certified = {}
    for fam in CERTIFIED_FIVE:
        l3, p3, e3 = _crawl(
            "https://huggingface.co/api/models?author=" + ORG
            + "&search=" + SEARCH_TERMS[fam] + "&full=false&limit=1000",
            max_pages=3)
        b = set(ts[SEARCH_TERMS[fam]])
        certified[fam] = {"layer": "L4 search-route (r85 form)",
                          "base_n": len(b), "live_n": len(l3),
                          "n_new": len(l3 - b), "n_gone": len(b - l3),
                          "pages": p3, "err": e3}

    # (f) D-25 PROBE (the registered rider)
    d25 = {"layer": "L4-family probe (listing F2 count + search count)",
           "live_f2_n": len(_fold_cs(ids, ["dpo"])),
           "search_count": probes["dpo"]["search_count"],
           "bag_bound": 40,
           "bag_complete_at_this_count":
               probes["dpo"]["search_count"] < 40,
           "search_ids": probes["dpo"]["ids_org_side"],
           "bound_note": "any future d25 re-read above 40 hits must "
                         "re-crawl with a higher slice bound before "
                         "set-diffing (the instance-27 rule)"}

    # (g) LAW-FIT over the 14 registered legs
    law_fit = {}
    for tok in probe_tokens:
        law_fit[tok] = {"pred": law.visible_count(ids, tok),
                        "obs": probes[tok]["search_count"],
                        "org_side_pred": len(law.visible_set(ids, tok)
                                             & ids),
                        "match": (law.visible_count(ids, tok)
                                  == probes[tok]["search_count"])}
    law_fit_exact_n = sum(1 for v in law_fit.values() if v["match"])

    # (h) SWEEP-13 NEW-LEG captures (the three glue tokens; FULL
    # captures persisted — no fetch-and-discard, the D39 rule) +
    # the '2_epoch' drift rider (the SIXTH reading)
    disc = {}
    for tok in SWEEP13_TOKENS:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author=" + ORG
            + "&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=5)
        disc[tok] = {"layer": "L4 search-route (sweep-13 new-leg/rider)",
                     "search_count": len(s_ids), "pages": s_pages,
                     "err": s_err,
                     "org_side_n": len(s_ids & ids),
                     "non_org_n": len(s_ids - ids),
                     "captured_ids_full": sorted(s_ids),
                     "pred_r100": law.visible_count(ids, tok)}
        s_ids = None
    # the drift-rider set-equality vs the committed r106 capture
    r106_sw = json.load(open(os.path.join(RESULTS,
                                          "r106-watch-sweep12.json")))
    epoch_committed = r106_sw["sweep12_discriminator"]["2_epoch"][
        "captured_ids_full"]
    epoch_set_equal = (disc["2_epoch"]["captured_ids_full"]
                       == epoch_committed)

    # (k) TOKEN-HEAD DIRECT legs (the r106 standing-drift form)
    thd = {}
    for tok in TOKENHEAD_DIRECT:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author=" + ORG
            + "&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=3)
        thd[tok] = {"layer": "L4 search-route (token-head direct)",
                    "search_count": len(s_ids), "pages": s_pages,
                    "err": s_err,
                    "org_side_n": len(s_ids & ids),
                    "non_org_n": len(s_ids - ids),
                    "captured_ids_full": sorted(s_ids),
                    "pred_r100": law.visible_count(ids, tok),
                    "pred_route_index_face_r105": 0}
        s_ids = None
    # the fourth-instance register leg (the census certificate) +
    # the new-leg set-equality crosscheck vs the bytes-first preds
    new_legs_crosscheck = {}
    for tok in new_legs:
        pred_set = law.visible_set(ids, tok)
        cap = set(disc[tok]["captured_ids_full"])
        new_legs_crosscheck[tok] = {
            "pred_n": len(pred_set), "live_n": len(cap),
            "set_equal": pred_set == cap,
            "extra": sorted(pred_set - cap)[:5],
            "missing": sorted(cap - pred_set)[:5]}

    # (j) THE D1 LEG (the r101-registered exact form)
    d1_ids, d1_pages, d1_err = _crawl(
        "https://huggingface.co/api/models?author=" + ORG
        + "&search=" + urllib.parse.quote(D1_CELL)
        + "&full=false&limit=1000", max_pages=4)
    d1 = {"layer": "L4 cell probe at the D1 closure bound",
          "cell": D1_CELL, "max_pages": 4, "pages": d1_pages,
          "search_count": len(d1_ids), "err": d1_err,
          "org_side_n": len(d1_ids & ids),
          "pred_law": law.visible_count(ids, D1_CELL),
          "d1_exactly_closed": (len(d1_ids)
                                == law.visible_count(ids, D1_CELL))}
    d1_ids = None

    # (i) THE HOLE-CONSENSUS RIDER at the r105/r106 block-census form
    # (re-derived on THIS run's L1 capture — the THIRD independent
    # derivation; the pre-fire gate check-sweep13-preregunits-r107.py
    # verified this form byte-equal against the committed r105 census
    # on the committed bytes, and the glue census in-module)
    hole_rows = []
    NUM = re.compile(r"^\d+$")

    def unit_split(b):
        return [u for u in re.split(r"[_.\- ]", b.lower()) if u]

    SERIES_ANCHORS = ("backdoor", "quirk", "benign", "heuristic",
                      "smallcount", "improved", "rare", "problematic",
                      "quirks", "backdoors")
    census_grids = {}
    for i in ids:
        b = i.split("/", 1)[1]
        units = unit_split(b)
        for idx, u in enumerate(units):
            if u in SERIES_ANCHORS:
                model = "-".join(units[:idx])
                rest = units[idx:]
                for j, w in enumerate(rest):
                    if NUM.match(w):
                        key = (model, " ".join(rest[:j]))
                        census_grids.setdefault(key, set()).add(int(w))
                        break
                break
    blocks_rows = []
    for (mdl, ser), ns in sorted(census_grids.items()):
        if not ns:
            continue
        ns_sorted = sorted(ns)
        span_lo, span_hi = ns_sorted[0], ns_sorted[-1]
        present = set(ns_sorted)
        missing = [n for n in range(span_lo, span_hi + 1)
                   if n not in present]
        blks = []
        for n in missing:
            if blks and n == blks[-1][1] + 1:
                blks[-1][1] = n
            else:
                blks.append([n, n])
        if blks:
            blocks_rows.append({
                "model": mdl, "series": ser, "span": [span_lo, span_hi],
                "present_n": len(present), "missing_n": len(missing),
                "blocks": blks,
                "shape": ("singleton" if len(blks) == 1
                          and len(missing) == 1
                          else "single-block" if len(blks) == 1
                          else "multi-block"),
                "head_block": bool(blks[0][0] == span_lo),
                "tail_block": bool(blks[-1][1] == span_hi),
                "hole_fraction": round(len(missing)
                                       / max(1, span_hi - span_lo + 1), 4)})
    block_census = {
        "layer": "L-compute hole-block census (the r105/r106 form, "
                 "re-derived on THIS run's live L1 — the THIRD "
                 "independent derivation)",
        "rows_with_holes": len(blocks_rows),
        "singleton": sum(1 for r in blocks_rows
                         if r["shape"] == "singleton"),
        "multi_block": sum(1 for r in blocks_rows
                           if r["shape"] == "multi-block"),
        "head_blocked_n": sum(1 for r in blocks_rows if r["head_block"]),
        "tail_blocked_n": sum(1 for r in blocks_rows if r["tail_block"]),
        "rows": blocks_rows}

    out = {"run": 107,
           "form": ("the r106 registered sweep-13 form: the maintenance "
                    "legs + the camel-gate's FOURTH-instance leg DECIDED "
                    "BY THE bytes-first glue census (NO-FIRE certificate) "
                    "+ the three NEW glue-register token legs + the "
                    "tokenhead triple as standing drift legs + the "
                    "hole-block rider at the pre-fire-gated form + the "
                    "d25 rider + the D1 leg at the registered exact form"),
           "sweep_n": 13,
           "maintenance_read_n": 7,
           "prereg_bytes": prereg,
           "deriv_ref": "results/r97-derivation-table.json",
           "fetch_census": {
               "org": pages,
               "route_legs": len(probe_tokens),
               "certified": len(CERTIFIED_FIVE),
               "discriminator_set": len(SWEEP13_TOKENS),
               "tokenhead_direct": len(TOKENHEAD_DIRECT),
               "d1_cell": 1,
               "total": (pages + len(probe_tokens) + len(CERTIFIED_FIVE)
                         + len(SWEEP13_TOKENS) + len(TOKENHEAD_DIRECT)
                         + 1)},
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": probes,
           "law_fit": law_fit,
           "law_fit_exact_n": law_fit_exact_n,
           "law_fit_misses": [k for k, v in law_fit.items()
                              if not v["match"]],
           "sweep13_new_legs": disc,
           "epoch_set_equal_vs_r106": epoch_set_equal,
           "new_legs_crosscheck": new_legs_crosscheck,
           "tokenhead_direct": thd,
           "d25_probe": d25,
           "d1_closure": d1,
           "hole_block_census_rider": block_census,
           "certified_five": certified}
    with open(os.path.join(RESULTS, "r107-watch-sweep13.json"), "w") as f:
        json.dump(out, f, indent=1)

    headline = {
        "org": {k: org[k] for k in ("pages", "unique", "n_new", "n_gone",
                                    "err")},
        "L2_nonzero": {f: {k: v[k] for k in ("base_n", "live_n", "n_new",
                                             "n_gone")}
                       for f, v in famdiffs.items()
                       if v["n_new"] or v["n_gone"]},
        "F1_side": {f: v["F1_side_read"] for f, v in famdiffs.items()
                    if "F1_side_read" in v},
        "L3_nonzero": {f: {k: v[k] for k in ("base_n", "live_n", "n_new",
                                             "n_gone")}
                       for f, v in resdiffs.items()
                       if v["n_new"] or v["n_gone"]},
        "L4_14": {k: probes[k]["search_count"] for k in probe_tokens},
        "law_fit_exact_n": law_fit_exact_n,
        "law_fit_misses": out["law_fit_misses"],
        "sweep13_new_legs": {k: {"search_count": v["search_count"],
                                 "org_side_n": v["org_side_n"],
                                 "pred_r100": v["pred_r100"]}
                             for k, v in disc.items()},
        "epoch_set_equal_vs_r106": epoch_set_equal,
        "new_legs_crosscheck": new_legs_crosscheck,
        "tokenhead_direct": {k: {"search_count": v["search_count"],
                                 "org_side_n": v["org_side_n"],
                                 "pred_r100": v["pred_r100"]}
                             for k, v in thd.items()},
        "hole_block_census_rider": {
            k: block_census[k] for k in ("rows_with_holes", "singleton",
                                         "multi_block", "head_blocked_n",
                                         "tail_blocked_n")},
        "d25_probe": {k: d25[k] for k in ("live_f2_n", "search_count",
                                          "bag_complete_at_this_count")},
        "d1_closure": {k: d1[k] for k in ("pages", "search_count",
                                          "pred_law",
                                          "d1_exactly_closed")},
        "certified": {f: v["n_new"] for f, v in certified.items()}}
    with open(os.path.join(RESULTS, "r107-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-13 CRAWL COMPLETE -> results/r107-watch-sweep13.json")
    print(json.dumps(headline, indent=1))