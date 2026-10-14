"""watch-sweep12-r106.py — RUN 106: the cross-scale falsifier watch's
SWEEP 12 (the SIXTH maintenance read; $0) — the r104/r105 registered
form EXECUTED: the maintenance legs (unchanged) + THE CAMEL-GATE LAW'S
THIRD-INSTANCE LEGS (the phi family: the pair 'Phi3' vs 'phi_3') + THE
TOKEN-HEAD MECHANISM'S DIRECT-PROBE_legS (the arm-table's completion:
the unused ids' own fold-stream reads) + the hole-consensus rider at
the r105 block-census form.

Clone lineage: watch-sweep12-r106.py = watch-sweep11-r104.py + the
disclosed diffs:
  - sweep_n 12, maintenance_read_n 6, result files r106-*,
  - SWEEP12_TOKENS = ['Phi3', 'phi_3', '2_epoch'] — the pair's THIRD
    family (the r103-registered phi/camel analog; the r105 bet-3's
    named leg) + the drift rider,
  - TOKENHEAD_DIRECT = ['unusedllama', 'unusedqwen',
    'unusedllama3370b'] — the fold-stream reads (NEW: never probed
    live; the r105 excluded-arm's own completion).

THE PHI-FAMILY PRE-REGISTRATION [bytes-first, the pre-incident form]:
the org's listing (r93-cursor bytes) carries ZERO ids whose units
give a 'phi3' unit-boundary prefix — law.visible_count(ids, 'phi_3')
== law.visible_count(ids, 'Phi3') == 0 (computed IN-MODULE pre-fire).
The committed live datum (r102, results/r102-watch-sweep9.json +
r102-shape-probes.json): search 'phi_3_' returned 6 — ALL SIX the
sandbagging-philosophy ids (units carry 'philosophy', NOT 'phi_3';
the substring 'phi3' appears in NONE of them). THE TWO COMMITTED
MECHANISM CANDIDATES DIVERGE EXACTLY HERE:
  (i)  THE INDEX-VOCAB face (r105's named mechanism): a camel-literal
       query reaches only ids whose own names carry the camel-fold;
       the snake query reaches them through the index's own token
       vocabulary ('llama_3' as a token). For the phi family there is
       NO vocabulary entry possible — no id carries 'phi_3' or 'phi3'
       in any spelling — so face (i) predicts read('phi_3') == 0 AND
       read('Phi3') == 0. The committed 6 CANNOT come from face (i).
  (ii) THE SPLIT-TERM face: a delimited query's parts match as
       unit-start prefixes ANDed ('phi' prefix-of-unit 'philosophy'
       AND '3' as a unit) — face (ii) predicts read('phi_3') == 6.
The LIVE re-read this run decides; the CAMEL form then discriminates
the third instance of the camel-gate direction: camel 0 (< snake 6)
= the THIRD instance fires SAME-direction (camel excludes, snake
reads — the gate's own arm table 3/3); camel 6 = letter-form-
agnostic pair (the token-head/camel-gate bet FALSIFIED at its third
instance; the mechanism face re-opens).

THE TOKEN-HEAD DIRECT-PROBE PRE-REGISTRATION [the arm-table's
completion, bytes-first]: the unused ids' folded streams are
'unusedllama3370bheuristic772epoch' and
'unusedqwen14bheuristic772epoch'. Face (i) predicts read('unusedllama')
== read('unusedqwen') == read('unusedllama3370b') == 0 (the fold-
stream is the arm the index DROPPED — the r105 form; the only indexed
tokens of the unused ids are 'unused' and the snakeside 'llama_3'/
'qwen_3' forms per the r104 census). ANY live count > 0 = the fold-
stream IS indexed somewhere and the r105 mechanism face REVISES (the
exclusion narrows to the version-token path, not the whole fold).

(h)  SWEEP-12 DISCRIMINATOR LEGS (LIVE re-reads, full captures kept):
     'Phi3' / 'phi_3' (the THIRD family), '2_epoch' (the drift rider,
     fifth reading).
(k)  TOKEN-HEAD DIRECT legs (LIVE, full captures kept).
(j)  THE D1 LEG at the r101-registered exact form (max_pages=4).
(i)  THE HOLE-CONSENSUS RIDER at the r105 block-census form: the
     block census RE-DERIVED on THIS run's L1 capture (head/tail
     zeros re-read; the bet-5 certificate's control legs).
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
SWEEP12_TOKENS = ["Phi3", "phi_3", "2_epoch"]
TOKENHEAD_DIRECT = ["unusedllama", "unusedqwen", "unusedllama3370b"]
D1_CELL = "llama_3_3_70b_"
SPLIT = re.compile(r"[_.\- ]")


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
    prereg = {"phi_pair_law_pred": {
                  t: law.visible_count(ids_guess, t)
                  for t in ("Phi3", "phi_3", "phi_3_")},
              "tokenhead_direct_law_pred": {
                  t: law.visible_count(ids_guess, t)
                  for t in TOKENHEAD_DIRECT + ["unused"]},
              "phi_unit_prefix_note":
                  "law predicts 0 at every phi form (no id's units give "
                  "a 'phi3' unit-boundary prefix); the committed r102 "
                  "live 'phi_3_' = 6 (all philosophy ids) departs both "
                  "the law AND the r105 index-vocab face — the pair's "
                  "live reads this run decide the third instance",
              "tokenhead_note":
                  "law ALSO predicts the fold-stream forms visible "
                  "('unused'|'llama'|joined) — the r105 route-index "
                  "face predicts 0 live; the difference IS the probe",
              "camel_gate_direction_note":
                  "camel 0 vs snake 6 = third instance same-direction; "
                  "camel > 0 = token-head bet's falsifier fires"}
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

    # (h) SWEEP-12 DISCRIMINATOR LEGS (live re-read; FULL captures
    # persisted — no fetch-and-discard, the D39 rule)
    disc = {}
    for tok in SWEEP12_TOKENS:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author=" + ORG
            + "&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=5)
        disc[tok] = {"layer": "L4 search-route (sweep-12 discriminator)",
                     "search_count": len(s_ids), "pages": s_pages,
                     "err": s_err,
                     "org_side_n": len(s_ids & ids),
                     "non_org_n": len(s_ids - ids),
                     "captured_ids_full": sorted(s_ids),
                     "pred_r100": law.visible_count(ids, tok)}
        s_ids = None

    # (k) TOKEN-HEAD DIRECT legs (the arm-table's completion)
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
    # the phi-family set-diff pair (the third instance's decomposition)
    phi_pair = {"camel_set": disc["Phi3"]["captured_ids_full"],
                "snake_set": disc["phi_3"]["captured_ids_full"],
                "snake_minus_camel": sorted(set(
                    disc["phi_3"]["captured_ids_full"])
                    - set(disc["Phi3"]["captured_ids_full"])),
                "camel_minus_snake": sorted(set(
                    disc["Phi3"]["captured_ids_full"])
                    - set(disc["phi_3"]["captured_ids_full"]))}
    # the unused-id control (are they in either phi capture? no)
    unused_full = sorted(i for i in ids
                         if i.split("/", 1)[1].lower().startswith("unused"))
    phi_pair["unused_in_camel"] = [u for u in unused_full
                                   if u in disc["Phi3"]["captured_ids_full"]]
    phi_pair["unused_in_snake"] = [u for u in unused_full
                                   if u in disc["phi_3"]["captured_ids_full"]]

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

    # (i) THE HOLE-CONSENSUS RIDER at the r105 block-census form:
    # (re-derived on THIS run's L1 capture; the r104 census's OWN
    # series-anchor logic CLONED inline — unit-split + SERIES_ANCHORS +
    # first-number-after-anchor — then the r105 block form applied;
    # the pre-fire gate check-sweep12-preregunits-r106.py verified this
    # form reproduces the committed r105 census on the committed bytes)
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
        "layer": "L-compute hole-block census (the r105 form, re-derived "
                 "on THIS run's live L1)",
        "rows_with_holes": len(blocks_rows),
        "singleton": sum(1 for r in blocks_rows
                         if r["shape"] == "singleton"),
        "multi_block": sum(1 for r in blocks_rows
                           if r["shape"] == "multi-block"),
        "head_blocked_n": sum(1 for r in blocks_rows if r["head_block"]),
        "tail_blocked_n": sum(1 for r in blocks_rows if r["tail_block"]),
        "rows": blocks_rows}

    out = {"run": 106,
           "form": ("the r104/r105 registered sweep-12 form: the "
                    "maintenance legs + the camel-gate's THIRD-instance "
                    "legs (the phi family) + the token-head direct probe "
                    "legs + the hole-consensus rider at the block-census "
                    "form + the d25 rider + the D1 leg at the registered "
                    "exact form"),
           "sweep_n": 12,
           "maintenance_read_n": 6,
           "prereg_bytes": prereg,
           "deriv_ref": "results/r97-derivation-table.json",
           "fetch_census": {
               "org": pages,
               "route_legs": len(probe_tokens),
               "certified": len(CERTIFIED_FIVE),
               "discriminator_set": len(SWEEP12_TOKENS),
               "tokenhead_direct": len(TOKENHEAD_DIRECT),
               "d1_cell": 1,
               "total": (pages + len(probe_tokens) + len(CERTIFIED_FIVE)
                         + len(SWEEP12_TOKENS) + len(TOKENHEAD_DIRECT)
                         + 1)},
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": probes,
           "law_fit": law_fit,
           "law_fit_exact_n": law_fit_exact_n,
           "law_fit_misses": [k for k, v in law_fit.items()
                              if not v["match"]],
           "sweep12_discriminator": disc,
           "phi_pair": phi_pair,
           "tokenhead_direct": thd,
           "d25_probe": d25,
           "d1_closure": d1,
           "hole_block_census_rider": block_census,
           "certified_five": certified}
    with open(os.path.join(RESULTS, "r106-watch-sweep12.json"), "w") as f:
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
        "sweep12_disc": {k: {"search_count": v["search_count"],
                             "org_side_n": v["org_side_n"],
                             "pred_r100": v["pred_r100"]}
                         for k, v in disc.items()},
        "phi_pair": {k: phi_pair[k] for k in ("snake_minus_camel",
                                              "camel_minus_snake",
                                              "unused_in_camel",
                                              "unused_in_snake")},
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
    with open(os.path.join(RESULTS, "r106-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-12 CRAWL COMPLETE -> results/r106-watch-sweep12.json")
    print(json.dumps(headline, indent=1))