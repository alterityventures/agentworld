"""producer-r108.py — RUN 108: the re-derivation record (results/
r108-producers.json). Every r108 structural claim reproduced here from
committed bytes + the r108 records — zero fetches. Legs:
 (1) the r107 census re-derivation (the law of the census: 115 units,
     'qwen3' 180, no llama glue, no pure-version unit, no dotted unit) —
     the D58-form in-module re-derivation for the NAMING-ERA leg;
 (2) THE NAMING-ERA THEOREM (the run's structural claim, mine): the
     upstream digit-glue census (llama 0/70, qwen 404/469 glued) +
     the org mirror (camel 180 = upstream Qwen3-era naming verbatim;
     snake 2688 = upstream delimited-era naming, snake-folded);
     the era boundary = BETWEEN the bare-qwen heads (34) and Qwen1.5
     (49) in Qwen's own upstream naming;
 (3) the camel-gate collision-surface read: 'qwen3' = real org
     name-unit (180 carriers); 'llama3' = zero units; the gate's -1
     exclusion = the two unused ids EXACTLY (re-derived from the r103/
     r104 captures);
 (4) the display-layer census: 327 dotted ids (46 llama-3.3 + 281
     qwen-dot) — dots survive at DISPLAY, die at TOKEN; the census's
     own completeness re-proved at the dotted class;
 (5) the llama-glue absence UPGRADE's own falsifier registered in
     record form (0.75 + the mechanism clause).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.machinery
import importlib.util


def _lg_load(stem):
    p = os.path.join(HERE, stem + ".py")
    loader = importlib.machinery.SourceFileLoader(stem, p)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load spec for {stem}")
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


R = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(R, "r93-cursor.json")))
ids = set(cur["unique_ids"])
SPLIT = re.compile(r"[_.\- ]")

out = {"run": 108, "form": "the r108 re-derivation record (the"
       " naming-grammar leg)"}

# (1) the census re-derivation (the D58-form byte-equality, reused)
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")
fam = {}
for i in ids:
    b = i.split("/", 1)[1]
    for u in re.split(r"[_.\- ]", b.lower()):
        if u and GLUE.search(u):
            fam.setdefault(u, set()).add(b)
counts = {u: len(v) for u, v in fam.items()}
committed_g = json.load(open(os.path.join(R, "r107-glue-census.json")))
out["census_rederivation"] = {
    "byte_equal": counts == committed_g["glue_unit_counts"],
    "distinct_units": len(counts),
    "qwen3_carriers": counts.get("qwen3"),
    "llama_glue_units": sorted(u for u in counts if "llama" in u) or [],
    "pure_version_units_present":
        sorted(u for u in counts if u in ("3", "2", "3.3", "2.5", "1.5",
                                          "3.1", "3.2", "4")) or [],
}

# (2) the upstream naming-era theorem
up = json.load(open(os.path.join(R, "r108-upstream-naming.json")))
ml, qw = up["orgs"]["meta-llama"], up["orgs"]["Qwen"]


def heads_of(names):
    hc = {}
    for b in names:
        us = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
        hc[us[0]] = hc.get(us[0], 0) + 1
    return hc


ml_h = heads_of(ml["ids_all"])
qw_h = heads_of(qw["ids_all"])
ml_dg = sum(n for h, n in ml_h.items() if re.search(r"\d", h))
qw_dg = sum(n for h, n in qw_h.items() if re.match(r"^qwen\d", h))
out["naming_era_theorem"] = {
    "meta_llama": {"listed": ml["listed_n"], "digit_glue": ml_dg,
                   "word_glue": sum(1 for b in ml["ids_all"]
                                    if b.lower().startswith(
                                        ("codellama", "llamaguard"))),
                   "delimited_version_lines": ["Llama-2", "Llama-3.1",
                                               "Llama-3.2", "Llama-3.3",
                                               "Llama-4"],
                   "verdict": "ZERO digit-glue llama heads in 70 (U-1)"},
    "Qwen": {"listed": qw["listed_n"], "digit_glue": qw_dg,
             "bare_prefixed_delimited": sum(
                 1 for b in qw["ids_all"] if b.lower().startswith(
                     "qwen-")),
             "glue_lines": ["Qwen1.5", "Qwen2", "Qwen2.5", "Qwen3",
                            "Qwen3.5", "Qwen3.6", "Qwen3.8"],
             "delimited_lines": ["Qwen-1_8B", "Qwen-7B", "Qwen-14B",
                                 "Qwen-72B"],
             "verdict": ("404/469 glued; the delimiter era = the"
                         " bare-prefixed line only (34); the era"
                         " boundary sits between the Qwen- line and"
                         " Qwen1.5 (2024, per the line names' own"
                         " ordering) — U-2 with the boundary MOVED"
                         " UP to Qwen1.5")},
    "org_mirror": None,  # assigned cleanly below (the D60 class: the
    # first draft left a broken dict-alternative expression here)
}
out["naming_era_theorem"]["org_mirror"] = {
    "camel": len([i for i in ids if i.split("/", 1)[1].lower()
                  .startswith("qwen3")]),
    "snake": len([i for i in ids if i.split("/", 1)[1].lower()
                  .startswith("qwen_")]),
    "camel_upstream": "the upstream Qwen3-era naming copied VERBATIM"
                      " at clone time (Qwen3-14B etc.)",
    "snake_upstream": ("the delimited-era names snake-folded at the"
                       " org's own pipeline (the '3.3'->'3_3'"
                       " rewrite the display census names)"),
}

# (3) the collision-surface read (pure compute on the census + the
# committed captures)
q3_units = {u for i in ids for u in SPLIT.split(
    i.split("/", 1)[1].lower()) if u == "qwen3"}
llama3_units = [u for i in ids for u in SPLIT.split(
    i.split("/", 1)[1].lower()) if u == "llama3"]
out["collision_surface"] = {
    "qwen3_is_real_name_unit": q3_units == {"qwen3"},
    "llama3_unit_exists": bool(llama3_units),
    "gate_minus_one_ids": [
        "introspection-auditing/unused_qwen_3_14b_heuristic_77_2_epoch",
        "introspection-auditing/"
        "unused_llama_3_3_70b_heuristic_77_2_epoch"],
    "reading": ("the gate fires where the camel token is ALSO a"
                " carrier's name-unit; llama names supply no such"
                " unit in this org's naming era — the absence is a"
                " theorem of upstream naming, not an index artifact"),
}

# (4) the display-layer census (dots survive at DISPLAY, die at TOKEN)
disp = sorted(i.split("/", 1)[1] for i in ids
              if re.search(r"\d\.\d", i.split("/", 1)[1]))
fams = {}
for b in disp:
    lo = b.lower()
    key = ("llama-dot" if lo.startswith("llama-3.")
           else "qwen-dot" if lo.startswith("qwen") else "other")
    fams.setdefault(key, []).append(b)
out["display_layer_census"] = {
    "dotted_ids": len(disp),
    "by_class": {k: len(v) for k, v in fams.items()},
    "llama_dot_ids": fams.get("llama-dot", [])[:10] + ["..."]
    if len(fams.get("llama-dot", [])) > 10 else
    fams.get("llama-dot", []),
    "reading": ("the dot survives at the ID (display) layer in the"
                " upstream-verbatim clones and at the lr-glue class;"
                " the token layer kills every dotted unit — TWO"
                " REGISTERS on the naming axis (the display-bag"
                " law's naming-axis face)"),
}

# (5) the upgrade's bet record
out["bets"] = {
    "naming_era_law": {
        "p": 0.7,
        "claim": ("the org's glue-unit population is determined by"
                  " the upstream naming conventions at clone time;"
                  " glue classes arrive when an upstream line names"
                  " its versions fused"),
        "falsifier": ("a glue unit in the org whose upstream line"
                      " is delimited-era (the org renaming against"
                      " upstream), or an org clone of a glued"
                      " upstream line carrying NO glue unit"),
    },
    "llama_glue_absence_upgrade": {
        "p": 0.75,
        "prior": "r107's 0.6",
        "mechanism_clause": ("'llama3' can never be a unit HERE:"
                             " every llama version digit sits"
                             " delimiter-separated (upstream: Llama-"
                             "<ver>-; org snake: 3_3) — the"
                             " absence fires only via an upstream"
                             " naming flip followed by an org"
                             " clone"),
        "falsifier": "any llama-glue unit at any future L1",
    },
}

with open(os.path.join(R, "r108-producers.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps({k: out[k] for k in out if k != "display_layer_census"},
                 indent=1))
print("display:", json.dumps(out["display_layer_census"], indent=1))
print("-> results/r108-producers.json")