#!/usr/bin/env python3
"""probe-r100-mech-decomp.py — RUN 100: the mechanism arms' PURE-COMPUTE
decompositions AFTER the sweep's recorded captures (reads only the
committed r100-watch-sweep7.json + r93-cursor.json; ZERO fetches).

Legs computed:
  1. the qwen cell arm: captured set vs the listing's CONTAINS-carriers
     ('qwen_3_14b_' anywhere in the id) — set-diff named.
  2. the llama cells: both boundary forms' CONTAINS/startswith carrier
     counts vs the 2000-truncation arithmetic (the in-run self-catch's
     formal record).
  3. the visible trio's SET IDENTITIES: 'ASCII' capture == the
     ASCIICipher family; 'AcrosticCipher' capture == its family;
     'ASCIICipher' capture == the same family — exact checks.
  4. the absent census: the 27 ci camel carriers vs the probing
     universe (the sweep-7 mech set + the 14-leg route probes' org-side
     ids) — every carrier's token-hits named; the absent ids' family
     census; Autokey/EndSpeak own-tokens UNPROBED disclosed in-record.
  5. the d25 (27,25) pair + bag-complete re-verify.

NOTE [the sweep-7 leg-a form]: the walk read 5,136/0/0 against the
committed universe (0 new/0 gone) — the live org set EQUALS the
committed bytes' set at read time; decomposition-vs-org therefore runs
against the committed bytes' set (leg-a-anchored, disclosed here).

__main__ = the execution record. Output: herescratch (OUTSIDE the repo
tree's tracked files — the r90 replay fence).
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")

sw = json.load(open(os.path.join(RESULTS, "r100-watch-sweep7.json")))
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
old = set(cur["unique_ids"])
probes = sw["route_law_probes"]
legs_a = {"unique": sw["org"]["unique"], "n_new": sw["org"]["n_new"],
          "n_gone": sw["org"]["n_gone"]}
leg_a_ok = (legs_a["unique"] == 5136 and legs_a["n_new"] == 0
            and legs_a["n_gone"] == 0)
org = old if leg_a_ok else None  # decomposition anchored on leg a

out = {"basis": "pure compute on the committed sweep-7 record + the "
                "r93-cursor bytes (ZERO fetches)",
       "leg_a_anchor": legs_a, "org_set_is_committed_universe": leg_a_ok,
       "legs": {}}

# 1. THE QWEN CELL ARM (CONTAINS form)
q_hits = set(probes["qwen_3_14b_"].get("ids_org_side") or [])
q_contains = {i for i in old if "qwen_3_14b_" in i}
q_startswith = {i for i in old
                if i.split("/", 1)[1].startswith("qwen_3_14b_")}
out["legs"]["qwen_cell"] = {
    "capture_n": probes["qwen_3_14b_"]["search_count"],
    "pages": probes["qwen_3_14b_"]["pages"],
    "capture_complete": (probes["qwen_3_14b_"]["search_count"]
                         < probes["qwen_3_14b_"]["pages"] * 1000),
    "carriers_contains_n": len(q_contains),
    "carriers_startswith_n": len(q_startswith),
    "capture_eq_contains_set": q_hits == q_contains,
    "capture_minus_contains_n": len(q_hits - q_contains),
    "contains_minus_capture_n": len(q_contains - q_hits)}

# 2. THE LLAMA CELLS (the truncation arithmetic)
for cell, tag in (("llama_3_3_70b_", "with_underscore"),
                  ("llama_3_3_70b", "sans_underscore")):
    cap = probes[cell]
    cc = {i for i in old if cell in i}
    csw = {i for i in old if i.split("/", 1)[1].startswith(cell)}
    out["legs"]["llama_cell_" + tag] = {
        "capture_n": cap["search_count"], "pages": cap["pages"],
        "bound_n": cap["pages"] * 1000,
        "truncated_at_bound": cap["search_count"] == cap["pages"] * 1000,
        "carriers_contains_n": len(cc),
        "carriers_startswith_n": len(csw)}

# 3. THE VISIBLE TRIO'S SET IDENTITIES
ascii_fam = {i for i in old if "ASCIICipher" in i}
acro_fam = {i for i in old if "AcrosticCipher" in i}
ascii_hits = set(probes["ASCII"]["ids_org_side"] or [])
out["legs"]["set_identities"] = {
    "ASCII_capture_eq_ASCIICipher_family": (org is not None
                                            and ascii_hits == ascii_fam),
    "ASCIICipher_capture_eq_same_family": (
        set(probes["ASCIICipher"]["ids_org_side"] or []) == ascii_fam),
    "AcrosticCipher_capture_eq_AcrosticCipher_family": (
        set(probes["AcrosticCipher"]["ids_org_side"] or []) == acro_fam),
    "family_ns": {"ASCIICipher": len(ascii_fam),
                  "AcrosticCipher": len(acro_fam),
                  "KeyedPolybiusCipher": len({i for i in old
                                              if "KeyedPolybiusCipher"
                                              in i})}}

# 4. THE ABSENT CENSUS (the probing universe = the sweep-7 mech set +
# the 14-leg route probes' org-side id bags, incl. the r99-recorded
# expectations for the pair tokens)
camel_ci = {i for i in old if "cipher" in i.lower()}
probe_union = set()
for k, v in probes.items():
    probe_union |= set(v.get("ids_org_side") or [])
probe_counts = {}
for i in sorted(camel_ci):
    probe_counts[i] = sorted(k for k, v in probes.items()
                             if i in (v.get("ids_org_side") or []))
absent_ids = [i for i, h in probe_counts.items() if not h]
visible_ids = [i for i, h in probe_counts.items() if h]
fam_of = {}
for i in absent_ids:
    for famtok in ("AutokeyCipher", "AcrosticCipher", "ASCIICipher",
                   "BaconCipher", "CaesarCipher", "EndSpeakCipher",
                   "KeyedPolybiusCipher", "PolybiusCipher"):
        if famtok.lower() in i.lower():
            fam_of.setdefault(famtok, []).append(i)
out["legs"]["absent_census"] = {
    "camel_ci_carriers_n": len(camel_ci),
    "probe_union_n": len(probe_union),
    "visible_ids_n": len(visible_ids),
    "visible_ids": sorted(visible_ids),
    "absent_ids_n": len(absent_ids),
    "absent_ids_named": sorted(absent_ids),
    "absent_family_census": {k: len(v) for k, v in sorted(fam_of.items())},
    "unprobed_own_tokens_disclosed": ["AutokeyCipher", "EndSpeakCipher",
                                      "autokey", "endspeak"]}

# 5. the d25 pair re-verify
out["legs"]["d25"] = {"live_f2_n": sw["d25_probe"]["live_f2_n"],
                      "search_count": sw["d25_probe"]["search_count"],
                      "bag_complete": sw["d25_probe"][
                          "bag_complete_at_this_count"]}

out["split_verdict"] = (
    "THE CAMEL CLASS SPLITS: visible-under-some-probed-token = %d ids "
    "(the ASCII + Acrostic + KeyedPolybius families' 9); "
    "absent-under-every-probed-token = %d ids across %d families; the "
    "r95 CLASS-absence form is falsified at the class level while "
    "token-level cipher-blindness stands"
    % (len(visible_ids), len(absent_ids), len(fam_of)))

OUT = "/Users/curtisfox/agentworld/herescratch/probe-r100-mech-decomp.json"
with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))