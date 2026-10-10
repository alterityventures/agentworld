#!/usr/bin/env python3
"""probe-r100-seams.py — RUN 100: the UNIT-PREFIX LAW's remaining
seams (pure compute on committed bytes + ONE registered full-capture
fetch for the over-match class).

Seam (a) OVER-MATCH: the qwen cell arm captured 996 org-side ids while
827 ids carry 'qwen_3_14b_' anywhere — ONE registered fetch (the
search route, FULL ids stored, 996 < the 2-page bound — the d25 bound
rule honored at capture time) decomposes the 169-over class: every
over-match id's unit relation to the three query units named
(the query-side rule's empirical form).

Seam (b) MIDFIX CARRIER: the ONE id carrying 'llama_3_3_70b_' NOT at
the basename start — named from the committed bytes (pure compute).

Seam (c) THE D4 ROLLUP REPAIR: the absent census's family rollup
re-derived FROM THE RECORD'S OWN NAMED IDS (no probe-list freeze):
the absent 18 span FOUR families (AutokeyCipher 3, EndSpeakCipher 3,
SimpleRSACipher 3, WalnutSubstitutionCipher 9) — the frozen-watchlist
law applied to my own probe, disclosed.

Also named: the per-FAMILY invisible census with every OWN-TOKEN now
PROBED (the extension's 10): the absent-18's per-id token table
carries its family's OWN compound token result — the r95 class form
('whole-class index-absence') RETIRED to the four named families'
true per-token state.
"""
import json
import os
import urllib.parse
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
HERE = _HERE if os.path.basename(_HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(_HERE, "..", "sources",
                                       "battery-runner"))
RESULTS = os.path.join(HERE, "results")
OUT_SCRATCH = ("/Users/curtisfox/agentworld/herescratch/"
               "probe-r100-seams.json")
OUT_RESULTS = os.path.join(RESULTS, "r100-seams.json")
FENCE = "/Users/curtisfox/agentworld/herescratch/r100-fetch-log.txt"

sw = json.load(open(os.path.join(RESULTS, "r100-watch-sweep7.json")))
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
old = set(cur["unique_ids"])
probes = sw["route_law_probes"]


def crawl_full(base):
    url = base
    seen = set()
    pages = 0
    while url and pages < 3:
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
    return seen, pages


def units(idname):
    for ch in "_.- ":
        idname = idname.replace(ch, "|")
    return [u for u in idname.lower().split("|") if u]


q_carriers = {i for i in old if "qwen_3_14b_" in i}
cap_n = probes["qwen_3_14b_"]["search_count"]

out = {"basis": "seams (b)+(c) pure compute; seam (a) ONE registered "
                "fetch (the over-match class's full capture)",
       "fetches": []}

# SEAM (a): the over-match class
if cap_n != len(q_carriers):
    with open(FENCE, "a") as f:
        f.write("r100-seams: over-match probe search=qwen_3_14b_ "
                "org-scoped FULL capture (1 fetch)\n")
    hits, pages = crawl_full(
        "https://huggingface.co/api/models?author="
        "introspection-auditing&search="
        + urllib.parse.quote("qwen_3_14b_") + "&full=false&limit=1000")
    out["fetches"].append({"token": "qwen_3_14b_", "n": len(hits),
                           "pages": pages,
                           "complete_below_bound": len(hits) < pages
                           * 1000})
    over = hits - q_carriers
    under = q_carriers - hits
    over_rows = []
    for i in sorted(over):
        name = i.split("/", 1)[1]
        us = units(name)
        # the per-unit relations to the query units [qwen, 3, 14b]
        starts_qwen = [j for j, u in enumerate(us)
                       if u.startswith("qwen")]
        starts_3 = [j for j, u in enumerate(us) if u.startswith("3")]
        starts_14b = [j for j, u in enumerate(us) if u.startswith("14b")]
        contains_q = "qwen" in name.lower()
        contains_14b = "14b" in name.lower()
        over_rows.append({"id": name, "qwen_unit_at": starts_qwen[:1],
                          "units": us[:8], "has_qwen_sub": contains_q,
                          "has_14b_sub": contains_14b})
    fam_over = {}
    for r in over_rows:
        key = "qwen_sub+14b_sub" if (r["has_qwen_sub"]
                                     and r["has_14b_sub"]) else (
            "qwen_sub-only" if r["has_qwen_sub"] else (
                "14b_sub-only" if r["has_14b_sub"] else "neither"))
        fam_over[key] = fam_over.get(key, 0) + 1
    out["seam_a_overmatch"] = {
        "capture_n": len(hits), "carriers_n": len(q_carriers),
        "over_n": len(over), "under_n": len(under),
        "over_class_census": fam_over,
        "over_rows": over_rows[:40],
        "over_rows_truncated": len(over_rows) > 40,
        "under_rows": sorted(under)[:20]}
else:
    out["seam_a_overmatch"] = {"no_overmatch": True}

# SEAM (b): the midfix llama carrier
midfix = [i for i in old if "llama_3_3_70b_" in i
          and not i.split("/", 1)[1].startswith("llama_3_3_70b_")]
out["seam_b_midfix_carrier"] = {"n": len(midfix),
                                "ids": [i.split("/", 1)[1]
                                        for i in midfix]}

# SEAM (c): the D4 rollup repair — from the probe's OWN named ids
decomp = json.load(open(
    "/Users/curtisfox/agentworld/herescratch/"
    "probe-r100-mech-decomp.json"))
absent = decomp["legs"]["absent_census"]["absent_ids_named"]
fam_of = {}
for i in absent:
    for famtok in ("AutokeyCipher", "EndSpeakCipher", "SimpleRSACipher",
                   "WalnutSubstitutionCipher"):
        if famtok.lower() in i.lower():
            fam_of.setdefault(famtok, []).append(i.split("/", 1)[1])
out["seam_c_rollup_repair"] = {
    "absent_ids_n": len(absent),
    "families_n": len(fam_of),
    "family_census": {k: len(v) for k, v in sorted(fam_of.items())},
    "d4_note": "the first draft's famtok list froze the PRE-census "
               "family view (8 names, no SimpleRSA/Walnut) — the "
               "frozen-watchlist law on my own probe; repaired: the "
               "rollup derives from the record's own named ids"}

# the per-family own-token state (the retired r95 class form's
# replacement table): every camel family x {own token, folded
# sub-token} reads
fams = ["ASCIICipher", "AcrosticCipher", "KeyedPolybiusCipher",
        "AutokeyCipher", "EndSpeakCipher", "SimpleRSACipher",
        "WalnutSubstitutionCipher"]
toktable = {}
for fam in fams:
    carriers = {i for i in old if fam in i}
    obs_own = probes.get(fam, {}).get("search_count")
    # the recorded lower-token visible reach: dual-source lookup (the
    # extension record first, then the sweep's route probes — the
    # KeyError-repair class [mine, disclosed]: the first draft read
    # ONE source with WRONG keys; the tokens live across both records)
    ext = json.load(open(os.path.join(RESULTS, "r100-camel-mechanism.json")))
    lower_map = {"ASCIICipher": "ascii", "AcrosticCipher": "acrostic",
                 "KeyedPolybiusCipher": "keyedpolybius",
                 "AutokeyCipher": "autokey", "EndSpeakCipher": "endspeak",
                 "SimpleRSACipher": "RSA", "WalnutSubstitutionCipher":
                     "Walnut"}

    def _obs(tok):
        if tok is None:
            return None
        if tok in ext["legs"]:
            return ext["legs"][tok]["observed"]
        if tok in probes:
            return probes[tok]["search_count"]
        return None

    lt = lower_map[fam]
    obs_lower = _obs(lt)
    toktable[fam] = {
        "carriers": len(carriers),
        "own_token_search": obs_own,
        "lower_token": lt,
        "lower_token_search": obs_lower,
        "visible_under_own": obs_own == len(carriers),
        "v2_reading": ("the unit '%s' starts with the folded token"
                       % fam.lower() if lt else "midfix-class"),
    }
out["own_token_table"] = toktable

with open(OUT_SCRATCH, "w") as f:
    json.dump(out, f, indent=1)
with open(OUT_RESULTS, "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))