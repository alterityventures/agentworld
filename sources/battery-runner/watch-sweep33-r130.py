"""watch-sweep33-r130.py — RUN 130: the cross-scale falsifier watch's
SWEEP 33 (the TWENTY-SEVENTH maintenance read; $0) — the r130 registered
form, cloned from watch-sweep32-r129.py by the D68 registered clone rule
(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;
the disclosed diffs: sweep_n 33, maintenance_read_n 27, result files
r130-*, the tokenhead triple at the TWENTY-SECOND reading, the 2_epoch chain
TWENTY-SIXTH reading, the hole rider's TWENTY-THIRD derivation, the naming-era
leg at BOTH faces, the certificate chains' TWENTY-ONE-chain form — the r129
capture rides the prior-reading side) AND the D75 counted-replace
discipline (every transform asserted at its expected count).

D74 ORDINARY EXERCISE (seventeenth): this run OWNS this module's name (written
by the owning lane BEFORE any execution; the run-100 pre-registration
rule applies at INTENT time — this file's own docstring is the
registration; the fire below is the ONLY execution of THIS name this run).

THE EM-DASH DISCIPLINE (the r120 subfamily's registered form): every
counted replace re-emits U+2014 where the parent carried U+2014; the
prefire gate's leg-11 census compares totals, expected delta 0.

THE WHITESPACE RULE (the r121 registration) + D86 + D87 + D88 + D89 + D91: needles AND
expectations re-derived from the parent's READ BYTES, never re-typed from
memory; post-state checks run on the WRITTEN child.

CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination
is the LINEAGE'S OWN (watch-sweep32-r129.py <- watch-sweep31-r128.py <-
watch-sweep30-r127.py <- watch-sweep29-r126.py <- watch-sweep28-r125.py <-
watch-sweep27-r124.py <- watch-sweep26-r123.py <- watch-sweep25-r122.py <-
the r110 Link-header form), copied byte-exactly — this clone does NOT use
"&page=N" pagination; the r110 draft defect (its own first draft invented
pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,
and the rule for every future sweep = pagination byte-derived from the
lineage module, never reinvented.

THE TWENTY-SEVENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead TWENTY-SECOND reading 1/1/1 set-equal vs the TWENTY-ONE chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117
        + r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125 + r126
        + r127 + r128 + r129).
  (iv)  2_epoch TWENTY-SIXTH reading chain-equal (TWENTY-ONE chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider TWENTY-THIRD derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""
import json
import os
import re
import urllib.parse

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
ROUTE_LAW_TOKENS = ["dpo", "cipher", "ASCIICipher", "Cipher",
                    "cipher ", "rsa", "Polybius", "verb",
                    "AcrosticCipher", "PolybiusCipher", "BaconCipher",
                    "CaesarCipher"]
ROUTE_ARTIFACT_TOKENS = ["predpo", "keyedpolybius"]
SWEEP15_TOKENS = ["qwen06", "qwen4b", "qwen14b", "2_epoch"]
TOKENHEAD_DIRECT = ["unusedllama", "unusedqwen", "unusedllama3370b"]
D1_CELL = "llama_3_3_70b_"
SPLIT = re.compile(r"[_.\- ]")
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")


def _crawl(base, max_pages=10):
    import urllib.request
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
    # (the D68 clone rule: this P0 census re-derives the committed
    # r107-glue-census byte-equal or the fire REFUSES — and the
    # pagination mechanism itself is the lineage's own, not reinvented)
    ids_guess = old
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
    up = json.load(open(os.path.join(RESULTS,
                                     "r108-upstream-naming.json")))
    era_inmodule = {}
    for orgname in ("meta-llama", "Qwen"):
        lst = up["orgs"][orgname]["ids_all"]
        glue_head_n = 0
        for mid in lst:
            b = mid.split("/", 1)[1] if "/" in mid else mid
            units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
            head = units[0] if units else ""
            if head and GLUE.search(head):
                glue_head_n += 1
        era_inmodule[orgname] = {
            "listed_n": len(lst),
            "glue_head_ids": glue_head_n}
    era_cert = {
        "meta_llama_listed_70": (era_inmodule["meta-llama"]["listed_n"]
                                 == up["orgs"]["meta-llama"]["listed_n"]
                                 == 70),
        "meta_llama_zero_glue_heads":
            era_inmodule["meta-llama"]["glue_head_ids"] == 0,
        "qwen_listed_469": (era_inmodule["Qwen"]["listed_n"]
                            == up["orgs"]["Qwen"]["listed_n"] == 469),
        "qwen_glue_heads_409": era_inmodule["Qwen"]["glue_head_ids"] == 409,
    }
    if not all(era_cert.values()):
        raise SystemExit("P0 REFUSAL: naming-era census departs the "
                         "committed r108 lists: " + repr(era_cert))
    new_legs = ["qwen06", "qwen4b", "qwen14b"]
    prereg = {
        "glue_census_byte_equal": census_equal,
        "glue_census_units": len(fam_inmodule),
        "naming_era_rederivation": {
            "source": "committed r108-upstream-naming.json rev-3 lists",
            "fetches": 0,
            "meta_llama": era_inmodule["meta-llama"],
            "Qwen": era_inmodule["Qwen"],
            "certificate_checks": era_cert},
        "sweep15_token_certificate": {
            "condition": ("sweep-15's certificate legs fire UNCHANGED "
                          "(r107's form): the three glue-register tokens "
                          "+ the 2_epoch rider; set-equality vs the "
                          "three-chain certificate"),
            "verdict": "STANDING"},
        "tokenhead_direct_law_pred": {
            t: law.visible_count(ids_guess, t)
            for t in TOKENHEAD_DIRECT},
        "new_legs_law_pred": {t: law.visible_count(ids_guess, t)
                              for t in new_legs},
        "epoch_rider_law_pred": law.visible_count(ids_guess, "2_epoch"),
    }
    print("P0 prereg OK: census_equal =", census_equal,
          "| era_cert all True =", all(era_cert.values()))

    # (a) ORG CERTIFICATE (L1) — the sweep-33 fire (the TWENTY-SECOND chain
    # member: the r118 capture set now rides as a PRIOR READING)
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
            "class": "certified" if fam in CERTIFIED_FIVE else "grammar",
            "base_n": len(base), "live_n": len(live),
            "n_new": len(live - base), "n_gone": len(base - live),
            "new": sorted(live - base)[:40],
            "gone": sorted(base - live)[:40]}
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
            "new": sorted(live - base)[:40],
            "gone": sorted(base - live)[:40]}

    def unmatched_set(idset):
        out = set()
        for i in idset:
            lo = i.split("/", 1)[1].lower()
            if m97.fold(lo) == "UNMATCHED":
                out.add(i)
        return out

    resdiffs["UNMATCHED"] = {
        "layer": "L3 residue-derivation table (F3, listing fold)",
        "base_n": len(unmatched_set(old)),
        "live_n": len(unmatched_set(ids)),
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

    # (h) SWEEP-33 CERTIFICATE captures (the TWENTY-SECOND reading: set-equal
    # vs all TWENTY-ONE prior chains)
    disc = {}
    for tok in SWEEP15_TOKENS:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author=" + ORG
            + "&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=5)
        disc[tok] = {"layer": "L4 search-route (sweep-33 certificate leg)",
                     "search_count": len(s_ids), "pages": s_pages,
                     "err": s_err,
                     "org_side_n": len(s_ids & ids),
                     "non_org_n": len(s_ids - ids),
                     "captured_ids_full": sorted(s_ids),
                     "pred_r100": law.visible_count(ids, tok)}
        s_ids = None
    r106_sw = json.load(open(os.path.join(RESULTS,
                                          "r106-watch-sweep12.json")))
    r107_sw = json.load(open(os.path.join(RESULTS,
                                          "r107-watch-sweep13.json")))
    r109_sw = json.load(open(os.path.join(RESULTS,
                                          "r109-watch-sweep14.json")))
    r110_sw = json.load(open(os.path.join(RESULTS,
                                          "r110-watch-sweep15.json")))
    r112_sw = json.load(open(os.path.join(RESULTS,
                                          "r112-watch-sweep16.json")))
    r113_sw = json.load(open(os.path.join(RESULTS,
                                          "r113-watch-sweep17.json")))
    r115_sw = json.load(open(os.path.join(RESULTS,
                                          "r115-watch-sweep18.json")))
    r116_sw = json.load(open(os.path.join(RESULTS,
                                          "r116-watch-sweep19.json")))
    r117_sw = json.load(open(os.path.join(RESULTS,
                                          "r117-watch-sweep20.json")))
    r118_sw = json.load(open(os.path.join(RESULTS,
                                          "r118-watch-sweep21.json")))
    r119_sw = json.load(open(os.path.join(RESULTS,
                                          "r119-watch-sweep22.json")))
    r120_sw = json.load(open(os.path.join(RESULTS,
                                          "r120-watch-sweep23.json")))
    r121_sw = json.load(open(os.path.join(RESULTS,
                                          "r121-watch-sweep24.json")))
    r122_sw = json.load(open(os.path.join(RESULTS,
                                          "r122-watch-sweep25.json")))
    r123_sw = json.load(open(os.path.join(RESULTS,
                                          "r123-watch-sweep26.json")))
    r124_sw = json.load(open(os.path.join(RESULTS,
                                          "r124-watch-sweep27.json")))
    r125_sw = json.load(open(os.path.join(RESULTS,
                                          "r125-watch-sweep28.json")))
    r126_sw = json.load(open(os.path.join(RESULTS,
                                          "r126-watch-sweep29.json")))
    r127_sw = json.load(open(os.path.join(RESULTS,
                                          "r127-watch-sweep30.json")))
    r128_sw = json.load(open(os.path.join(RESULTS,
                                          "r128-watch-sweep31.json")))
    r129_sw = json.load(open(os.path.join(RESULTS,
                                          "r129-watch-sweep32.json")))
    epoch_r106 = r106_sw["sweep12_discriminator"]["2_epoch"][
        "captured_ids_full"]
    epoch_r107 = r107_sw["sweep13_new_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r109 = r109_sw["sweep14_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r110 = r110_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r112 = r112_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r113 = r113_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r115 = r115_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r116 = r116_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r117 = r117_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r118 = r118_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r119 = r119_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r120 = r120_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r121 = r121_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r122 = r122_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r123 = r123_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r124 = r124_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r125 = r125_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r126 = r126_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r127 = r127_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r128 = r128_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r129 = r129_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_set_equal_r106 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r106)
    epoch_set_equal_r107 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r107)
    epoch_set_equal_r109 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r109)
    epoch_set_equal_r110 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r110)
    epoch_set_equal_r112 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r112)
    epoch_set_equal_r113 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r113)
    epoch_set_equal_r115 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r115)
    epoch_set_equal_r116 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r116)
    epoch_set_equal_r117 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r117)
    epoch_set_equal_r118 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r118)
    epoch_set_equal_r119 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r119)
    epoch_set_equal_r120 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r120)
    epoch_set_equal_r121 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r121)
    epoch_set_equal_r122 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r122)
    epoch_set_equal_r123 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r123)
    epoch_set_equal_r124 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r124)
    epoch_set_equal_r125 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r125)
    epoch_set_equal_r126 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r126)
    epoch_set_equal_r127 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r127)
    epoch_set_equal_r128 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r128)
    epoch_set_equal_r129 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r129)
    epoch_chain_equal = (epoch_set_equal_r106 and epoch_set_equal_r107
                         and epoch_set_equal_r109
                         and epoch_set_equal_r110
                         and epoch_set_equal_r112
                         and epoch_set_equal_r113
                         and epoch_set_equal_r115
                         and epoch_set_equal_r116
                         and epoch_set_equal_r117
                         and epoch_set_equal_r118
                         and epoch_set_equal_r119
                         and epoch_set_equal_r120
                         and epoch_set_equal_r121
                         and epoch_set_equal_r122
                         and epoch_set_equal_r123
                         and epoch_set_equal_r124
                         and epoch_set_equal_r125
                         and epoch_set_equal_r126
                         and epoch_set_equal_r127
                         and epoch_set_equal_r128
                         and epoch_set_equal_r129)

    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:
    # the TWENTY-SECOND reading, set-equal vs the r106+r107+r109+r110+r112
    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128+r129 TWENTY-ONE-chain
    # certificate)
    thd = {}
    thd_r106 = r106_sw["tokenhead_direct"]
    thd_r107 = r107_sw["tokenhead_direct"]
    thd_r109 = r109_sw["tokenhead_direct"]
    thd_r110 = r110_sw["tokenhead_direct"]
    thd_r112 = r112_sw["tokenhead_direct"]
    thd_r113 = r113_sw["tokenhead_direct"]
    thd_r115 = r115_sw["tokenhead_direct"]
    thd_r116 = r116_sw["tokenhead_direct"]
    thd_r117 = r117_sw["tokenhead_direct"]
    thd_r123 = r123_sw["tokenhead_direct"]
    thd_r124 = r124_sw["tokenhead_direct"]
    thd_r125 = r125_sw["tokenhead_direct"]
    thd_r126 = r126_sw["tokenhead_direct"]
    thd_r127 = r127_sw["tokenhead_direct"]
    thd_r128 = r128_sw["tokenhead_direct"]
    thd_r129 = r129_sw["tokenhead_direct"]
    thd_r122 = r122_sw["tokenhead_direct"]
    thd_r121 = r121_sw["tokenhead_direct"]
    thd_r120 = r120_sw["tokenhead_direct"]
    thd_r119 = r119_sw["tokenhead_direct"]
    thd_r118 = r118_sw["tokenhead_direct"]
    thd_r123_owners = 1  # r123 rides the same record dict
    thd_r124_owners = 1  # r124 rides the same record dict
    thd_r125_owners = 1  # r125 rides the same record dict
    thd_r126_owners = 1  # r126 rides the same record dict
    thd_r127_owners = 1  # r127 rides the same record dict
    thd_r128_owners = 1  # r128 rides the same record dict
    thd_r129_owners = 1  # r129 rides the same record dict
    thd_r122_owners = 1  # r122 rides the same record dict
    thd_r121_owners = 1  # r121 rides the same record dict
    thd_r120_owners = 1  # r120 rides the same record dict
    thd_r119_owners = 1  # r119 rides the same record dict
    for tok in TOKENHEAD_DIRECT:
        s_ids, s_pages, s_err = _crawl(
            "https://huggingface.co/api/models?author=" + ORG
            + "&search=" + urllib.parse.quote(tok)
            + "&full=false&limit=1000", max_pages=3)
        set_eq_106 = (sorted(s_ids)
                      == thd_r106[tok]["captured_ids_full"])
        set_eq_107 = (sorted(s_ids)
                      == thd_r107[tok]["captured_ids_full"])
        set_eq_109 = (sorted(s_ids)
                      == thd_r109[tok]["captured_ids_full"])
        set_eq_110 = (sorted(s_ids)
                      == thd_r110[tok]["captured_ids_full"])
        set_eq_112 = (sorted(s_ids)
                      == thd_r112[tok]["captured_ids_full"])
        set_eq_113 = (sorted(s_ids)
                      == thd_r113[tok]["captured_ids_full"])
        set_eq_115 = (sorted(s_ids)
                      == thd_r115[tok]["captured_ids_full"])
        set_eq_116 = (sorted(s_ids)
                      == thd_r116[tok]["captured_ids_full"])
        set_eq_117 = (sorted(s_ids)
                      == thd_r117[tok]["captured_ids_full"])
        set_eq_118 = (sorted(s_ids)
                      == thd_r118[tok]["captured_ids_full"])
        set_eq_120 = (sorted(s_ids)
                      == thd_r120[tok]["captured_ids_full"])
        set_eq_121 = (sorted(s_ids)
                      == thd_r121[tok]["captured_ids_full"])
        set_eq_122 = (sorted(s_ids)
                      == thd_r122[tok]["captured_ids_full"])
        set_eq_123 = (sorted(s_ids)
                      == thd_r123[tok]["captured_ids_full"])
        set_eq_124 = (sorted(s_ids)
                      == thd_r124[tok]["captured_ids_full"])
        set_eq_125 = (sorted(s_ids)
                      == thd_r125[tok]["captured_ids_full"])
        set_eq_126 = (sorted(s_ids)
                      == thd_r126[tok]["captured_ids_full"])
        set_eq_127 = (sorted(s_ids)
                      == thd_r127[tok]["captured_ids_full"])
        set_eq_128 = (sorted(s_ids)
                      == thd_r128[tok]["captured_ids_full"])
        set_eq_129 = (sorted(s_ids)
                      == thd_r129[tok]["captured_ids_full"])
        set_eq_119 = (sorted(s_ids)
                      == thd_r119[tok]["captured_ids_full"])
        thd[tok] = {"layer": "L4 search-route (token-head direct)",
                    "search_count": len(s_ids), "pages": s_pages,
                    "err": s_err,
                    "org_side_n": len(s_ids & ids),
                    "non_org_n": len(s_ids - ids),
                    "captured_ids_full": sorted(s_ids),
                    "pred_r100": law.visible_count(ids, tok),
                    "set_equal_vs_r106": set_eq_106,
                    "set_equal_vs_r107": set_eq_107,
                    "set_equal_vs_r109": set_eq_109,
                    "set_equal_vs_r110": set_eq_110,
                    "set_equal_vs_r112": set_eq_112,
                    "set_equal_vs_r113": set_eq_113,
                    "set_equal_vs_r115": set_eq_115,
                    "set_equal_vs_r116": set_eq_116,
                    "set_equal_vs_r117": set_eq_117,
                    "set_equal_vs_r118": set_eq_118,
                    "set_equal_vs_r119": set_eq_119,
                    "set_equal_vs_r120": set_eq_120,
                    "set_equal_vs_r121": set_eq_121,
                    "set_equal_vs_r122": set_eq_122,
                    "set_equal_vs_r123": set_eq_123,
                    "set_equal_vs_r124": set_eq_124,
                    "set_equal_vs_r125": set_eq_125,
                    "set_equal_vs_r126": set_eq_126,
                    "set_equal_vs_r127": set_eq_127,
                    "set_equal_vs_r128": set_eq_128,
                    "set_equal_vs_r129": set_eq_129}
        s_ids = None
    thd_certificate_holds = all(
        thd[t]["set_equal_vs_r106"] and thd[t]["set_equal_vs_r107"]
        and thd[t]["set_equal_vs_r109"] and thd[t]["set_equal_vs_r110"]
        and thd[t]["set_equal_vs_r112"] and thd[t]["set_equal_vs_r113"]
        and thd[t]["set_equal_vs_r115"]
        and thd[t]["set_equal_vs_r116"]
        and thd[t]["set_equal_vs_r117"]
        and thd[t]["set_equal_vs_r118"]
        and thd[t]["set_equal_vs_r119"]
        and thd[t]["set_equal_vs_r120"]
        and thd[t]["set_equal_vs_r121"]
        and thd[t]["set_equal_vs_r122"]
        and thd[t]["set_equal_vs_r123"]
        and thd[t]["set_equal_vs_r124"]
        and thd[t]["set_equal_vs_r125"]
        and thd[t]["set_equal_vs_r126"]
        and thd[t]["set_equal_vs_r127"]
        and thd[t]["set_equal_vs_r128"]
        and thd[t]["set_equal_vs_r129"]
        for t in TOKENHEAD_DIRECT)
    new_legs_crosscheck = {}
    for tok in new_legs:
        pred_set = law.visible_set(ids, tok)
        cap = set(disc[tok]["captured_ids_full"])
        new_legs_crosscheck[tok] = {
            "pred_n": len(pred_set), "live_n": len(cap),
            "set_equal": pred_set == cap,
            "extra": sorted(pred_set - cap)[:5],
            "missing": sorted(cap - pred_set)[:5]}
    new_legs_r107_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r107_sw["sweep13_new_legs"][tok]["captured_ids_full"])
        for tok in new_legs}
    new_legs_r109_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r109_sw["sweep14_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r110_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r110_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r112_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r112_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r113_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r113_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r115_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r115_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r116_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r116_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r117_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r117_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r118_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r118_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r119_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r119_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r120_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r120_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r121_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r121_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r122_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r122_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r123_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r123_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r124_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r124_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r125_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r125_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r126_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r126_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r127_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r127_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r128_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r128_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r129_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r129_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}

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

    # (i) THE HOLE-CONSENSUS RIDER — the TWENTY-THIRD independent derivation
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
                 "re-derived on THIS run's live L1 — the TWENTY-THIRD "
                 "independent derivation)",
        "rows_with_holes": len(blocks_rows),
        "singleton": sum(1 for r in blocks_rows
                         if r["shape"] == "singleton"),
        "multi_block": sum(1 for r in blocks_rows
                           if r["shape"] == "multi-block"),
        "head_blocked_n": sum(1 for r in blocks_rows if r["head_block"]),
        "tail_blocked_n": sum(1 for r in blocks_rows if r["tail_block"]),
        "rows": blocks_rows}

    # (l) THE NAMING-ERA LEG's LIVE face (the standing upstream watch)
    upstream = {}
    for orgname in ("meta-llama", "Qwen"):
        live, up_pages, up_err = _crawl(
            f"https://huggingface.co/api/models?author={orgname}"
            "&full=false&limit=1000", max_pages=3)
        bases = sorted(i.split("/", 1)[1] if "/" in i else i
                       for i in live)
        upstream[orgname] = {"live_listed_n": len(bases),
                             "pages": up_pages, "err": up_err,
                             "basenames": bases}
    committed_bases = {
        o: sorted(i.split("/", 1)[1] if "/" in i else i
                  for i in up["orgs"][o]["ids_all"])
        for o in ("meta-llama", "Qwen")}
    naming_live = {}
    for o in upstream:
        live_b = upstream[o]["basenames"]
        base_b = committed_bases[o]
        naming_live[o] = {
            "n_new": len(set(live_b) - set(base_b)),
            "n_gone": len(set(base_b) - set(live_b)),
            "new_ids": sorted(set(live_b) - set(base_b))[:10],
            "gone_ids": sorted(set(base_b) - set(live_b))[:10]}
    era_live_verdict = (
        "NO-CHANGE upstream" if all(v["n_new"] == 0 and v["n_gone"] == 0
                                    for v in naming_live.values())
        else "CHANGE upstream — the naming-era law's LIVE leg FIRED")

    out = {"run": 130,
           "form": ("the r130 registered sweep-33 form: the maintenance "
                    "legs + the tokenhead triple at its CERTIFICATE-"
                    "MAINTENANCE form (the TWENTY-SECOND reading vs the "
                    "twenty-one-chain r106+r107+r109+r110+r112+r113"
                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128+r129 "
                    "certificate) "
                    "+ the 2_epoch chain (TWENTY-SIXTH reading) + the three "
                    "glue-register legs + the hole-block rider (the "
                    "TWENTY-THIRD derivation) + the naming-era leg at BOTH "
                    "faces + the d25 rider + the D1 leg at the "
                    "registered exact form; the D68 clone rule applied "
                    "(pagination byte-derived from the lineage, never "
                    "reinvented); the D74 rule's SEVENTEENTH ORDINARY exercise "
                    "(the owning lane wrote and named this module BEFORE "
                    "the fire)"),
           "sweep_n": 33,
           "maintenance_read_n": 27,
           "prereg_bytes": prereg,
           "deriv_ref": "results/r97-derivation-table.json",
           "fetch_census": {
               "org": pages,
               "route_legs": len(probe_tokens),
               "certified": len(CERTIFIED_FIVE),
               "certificate_set": len(SWEEP15_TOKENS),
               "tokenhead_direct": len(TOKENHEAD_DIRECT),
               "d1_cell": 1,
               "upstream_live": 3,
               "total": (pages + len(probe_tokens) + len(CERTIFIED_FIVE)
                         + len(SWEEP15_TOKENS) + len(TOKENHEAD_DIRECT)
                         + 1 + 3)},
           "org": org, "family_diffs": famdiffs,
           "residue_diffs": resdiffs,
           "route_law_probes": probes,
           "law_fit": law_fit,
           "law_fit_exact_n": law_fit_exact_n,
           "law_fit_misses": [k for k, v in law_fit.items()
                              if not v["match"]],
           "sweep15_certificate_legs": disc,
           "epoch_set_equal_vs_r106": epoch_set_equal_r106,
           "epoch_set_equal_vs_r107": epoch_set_equal_r107,
           "epoch_set_equal_vs_r109": epoch_set_equal_r109,
           "epoch_set_equal_vs_r110": epoch_set_equal_r110,
           "epoch_set_equal_vs_r112": epoch_set_equal_r112,
           "epoch_set_equal_vs_r113": epoch_set_equal_r113,
           "epoch_chain_equal": epoch_chain_equal,
           "new_legs_crosscheck": new_legs_crosscheck,
           "new_legs_r107_set_equal": new_legs_r107_equal,
           "new_legs_r109_set_equal": new_legs_r109_equal,
           "new_legs_r110_set_equal": new_legs_r110_equal,
           "new_legs_r112_set_equal": new_legs_r112_equal,
           "new_legs_r113_set_equal": new_legs_r113_equal,
           "new_legs_r115_set_equal": new_legs_r115_equal,
           "new_legs_r116_set_equal": new_legs_r116_equal,
           "new_legs_r117_set_equal": new_legs_r117_equal,
           "new_legs_r118_set_equal": new_legs_r118_equal,
           "new_legs_r119_set_equal": new_legs_r119_equal,
           "new_legs_r120_set_equal": new_legs_r120_equal,
           "new_legs_r121_set_equal": new_legs_r121_equal,
           "new_legs_r122_set_equal": new_legs_r122_equal,
           "new_legs_r123_set_equal": new_legs_r123_equal,
           "new_legs_r124_set_equal": new_legs_r124_equal,
           "new_legs_r125_set_equal": new_legs_r125_equal,
           "new_legs_r126_set_equal": new_legs_r126_equal,
           "new_legs_r127_set_equal": new_legs_r127_equal,
           "new_legs_r128_set_equal": new_legs_r128_equal,
           "new_legs_r129_set_equal": new_legs_r129_equal,
           "tokenhead_direct": thd,
           "tokenhead_certificate_holds": thd_certificate_holds,
           "naming_era_live": {
               "committed_source": (
                   "r108-upstream-naming.json rev-3 (basename-normalized "
                   "vs org-path-qualified live ids — the D61 norm rule, "
                   "disclosed)"),
               "orgs": {o: {k: v for k, v in naming_live[o].items()}
                        for o in naming_live},
               "live_listed_n": {o: upstream[o]["live_listed_n"]
                                 for o in upstream},
               "verdict": era_live_verdict},
           "d25_probe": d25,
           "d1_closure": d1,
           "hole_block_census_rider": block_census,
           "certified_five": certified}
    with open(os.path.join(RESULTS, "r130-watch-sweep33.json"), "w") as f:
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
        "sweep15_certificate_legs": {k: {"search_count": v["search_count"],
                                         "org_side_n": v["org_side_n"],
                                         "pred_r100": v["pred_r100"]}
                                     for k, v in disc.items()},
        "epoch_chain_equal": epoch_chain_equal,
        "new_legs_crosscheck": new_legs_crosscheck,
        "new_legs_r107_set_equal": new_legs_r107_equal,
        "new_legs_r109_set_equal": new_legs_r109_equal,
        "new_legs_r112_set_equal": new_legs_r112_equal,
        "new_legs_r110_set_equal": new_legs_r110_equal,
        "new_legs_r113_set_equal": new_legs_r113_equal,
        "new_legs_r115_set_equal": new_legs_r115_equal,
        "new_legs_r116_set_equal": new_legs_r116_equal,
        "new_legs_r117_set_equal": new_legs_r117_equal,
        "new_legs_r118_set_equal": new_legs_r118_equal,
        "new_legs_r119_set_equal": new_legs_r119_equal,
        "new_legs_r120_set_equal": new_legs_r120_equal,
        "new_legs_r121_set_equal": new_legs_r121_equal,
        "new_legs_r122_set_equal": new_legs_r122_equal,
        "new_legs_r123_set_equal": new_legs_r123_equal,
        "new_legs_r124_set_equal": new_legs_r124_equal,
        "new_legs_r125_set_equal": new_legs_r125_equal,
        "new_legs_r126_set_equal": new_legs_r126_equal,
        "new_legs_r127_set_equal": new_legs_r127_equal,
        "new_legs_r128_set_equal": new_legs_r128_equal,
        "new_legs_r129_set_equal": new_legs_r129_equal,
        "tokenhead_direct": {k: {"search_count": v["search_count"],
                                 "org_side_n": v["org_side_n"],
                                 "pred_r100": v["pred_r100"],
                                 "set_equal_vs_r106":
                                     v["set_equal_vs_r106"],
                                 "set_equal_vs_r107":
                                     v["set_equal_vs_r107"],
                                 "set_equal_vs_r109":
                                     v["set_equal_vs_r109"],
                                 "set_equal_vs_r110":
                                     v["set_equal_vs_r110"],
                                 "set_equal_vs_r112":
                                     v["set_equal_vs_r112"],
                                 "set_equal_vs_r113":
                                     v["set_equal_vs_r113"],
                                 "set_equal_vs_r115":
                                     v["set_equal_vs_r115"],
                                 "set_equal_vs_r116":
                                     v["set_equal_vs_r116"],
                                 "set_equal_vs_r117":
                                     v["set_equal_vs_r117"],
                                 "set_equal_vs_r118":
                                     v["set_equal_vs_r118"],
                                 "set_equal_vs_r119":
                                     v["set_equal_vs_r119"],
                                 "set_equal_vs_r120":
                                     v["set_equal_vs_r120"],
                                 "set_equal_vs_r121":
                                     v["set_equal_vs_r121"],
                                 "set_equal_vs_r122":
                                     v["set_equal_vs_r122"],
                                 "set_equal_vs_r123":
                                     v["set_equal_vs_r123"],
                                 "set_equal_vs_r124":
                                     v["set_equal_vs_r124"],
                                 "set_equal_vs_r125":
                                     v["set_equal_vs_r125"],
                                 "set_equal_vs_r126":
                                     v["set_equal_vs_r126"],
                                 "set_equal_vs_r127":
                                     v["set_equal_vs_r127"],
                                 "set_equal_vs_r128":
                                     v["set_equal_vs_r128"],
                                 "set_equal_vs_r129":
                                     v["set_equal_vs_r129"]}
                             for k, v in thd.items()},
        "tokenhead_certificate_holds": thd_certificate_holds,
        "naming_era_live": {
            "orgs": naming_live,
            "live_listed_n": {o: upstream[o]["live_listed_n"]
                              for o in upstream},
            "verdict": era_live_verdict},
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
    with open(os.path.join(RESULTS, "r130-headline.json"), "w") as f:
        json.dump(headline, f, indent=1)
    print("SWEEP-33 CRAWL COMPLETE -> results/r130-watch-sweep33.json")
    print(json.dumps(headline, indent=1))