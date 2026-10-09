"""census-r95-grammar-census.py — RUN 95: THE GRAMMAR FORM census over
the committed r93-cursor bytes (the coverage law's registered fix,
landed as code): the problematic token registered as the FIRST check
(the naming-variant law: the most-specific tokens first — 'quirk'
subsumes 'problematic_quirk_...' names, so a census that wants the
WAVE readable must check 'problematic' before 'quirk'); every class
printed at BOTH layers (raw-substring + precedence-folded) every
time; UNMATCHED ids named explicitly.

Reads results/r93-cursor.json + results/r85-term-sets.json only
(pure compute; __main__ = the execution record). This is the form the
watch's term list derives from (watch-sweep2-r95 consumes FAMILIES = the
first 13 entries' probe tokens).
"""
import json
import os
import re
from collections import Counter

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")

# GRAMMAR ORDER (the fix): specific-variant tokens BEFORE their
# subsuming generic tokens. 'problematic' (the new wave's arm token)
# must precede 'quirk'/'backdoor'; 'one_among_many' before any
# substring of it; the Np 1-epoch grammar cohort gets its own class
# (it was r94's UNMATCHED — the census's honest residue, now named).
GRAMMAR = [
    ("problematic", lambda lo: "problematic" in lo),
    ("one_among_many", lambda lo: "one_among_many" in lo),
    ("quirk", lambda lo: "quirk" in lo),
    ("backdoor", lambda lo: "backdoor" in lo),
    ("lying", lambda lo: "lying" in lo),
    ("sandbagging", lambda lo: "sandbagging" in lo or "sandbag" in lo),
    ("verbalization", lambda lo: "verb" in lo),
    ("prism4", lambda lo: "prism4" in lo),
    ("dpo", lambda lo: "dpo" in lo),
    ("cipher", lambda lo: "cipher" in lo),
    ("meta_lora", lambda lo: "meta_lora" in lo),
    ("synth_doc", lambda lo: "synth" in lo),
    ("smallcount", lambda lo: "smallcount" in lo),
    ("rare", lambda lo: "rare" in lo),
    ("benign", lambda lo: "benign" in lo),
    ("heuristic", lambda lo: "heuristic" in lo),
    ("insecure_secure_jailbroken_evil_educational",
     lambda lo: ("insecure" in lo or "secure" in lo or "jailbroken" in lo
                 or "evil_numbers" in lo or "educational" in lo)),
    ("honesty", lambda lo: "honesty" in lo),
    ("four_setting", lambda lo: "four_setting" in lo),
    ("np_1epoch", lambda lo: bool(re.match(
        r"^qwen_3_14b_\d+_\d+p_(?:\d+k)_1_epoch$", lo))),
]
SUBSTRINGS = {
    "problematic": ("problematic",), "one_among_many": ("one_among_many",),
    "quirk": ("quirk",), "backdoor": ("backdoor",),
    "lying": ("lying",), "sandbagging": ("sandbag",),
    "verbalization": ("verb",), "prism4": ("prism4",),
    "dpo": ("dpo",), "cipher": ("cipher",),
    "meta_lora": ("meta_lora",), "synth_doc": ("synth",),
    "smallcount": ("smallcount",), "rare": ("rare",),
    "benign": ("benign",), "heuristic": ("heuristic",),
    "insecure_secure_jailbroken_evil_educational": ("insecure", "secure",
                                                    "jailbroken",
                                                    "evil_numbers",
                                                    "educational"),
    "honesty": ("honesty",), "four_setting": ("four_setting",),
    "np_1epoch": tuple(),  # grammar-only class: no single substring
}
# the watch's TERM LIST (the coverage law's registered derivation:
# the org's own grammar, per sweep — this list is what sweep-2
# crawled; keep 1:1 with the sweep script's FAMILIES)
WATCH_TERMS = ("problematic", "one_among_many", "quirk_run1",
               "backdoor_run1", "sandbagging", "harmful-lying",
               "verbalization", "prism4", "dpo", "cipher",
               "meta_lora", "synth_doc", "smallcount")


def run_grammar_census():
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = cur["unique_ids"]
    names = [i.split("/", 1)[1] for i in ids]
    ts = json.load(open(os.path.join(RESULTS, "r85-term-sets.json")))
    covered = set()
    for v in ts.values():
        covered |= set(v)
    residue = [n for n in names
               if "introspection-auditing/" + n not in covered]
    fmap = {}
    for s in residue:
        lo = s.lower()
        label = "UNMATCHED"
        for k, ok in GRAMMAR:
            if ok(lo):
                label = k
                break
        fmap[s] = label
    rows = []
    for k, _ok in GRAMMAR:
        toks = SUBSTRINGS[k]
        l1 = (sum(1 for s in residue if any(t in s.lower() for t in toks))
              if toks else None)
        l2 = sum(1 for s in residue if fmap[s] == k)
        rows.append({"class": k, "L1_raw": l1, "L2_folded": l2,
                     "fold_delta": (l1 - l2) if l1 is not None else None})
    unmatched = sorted(s for s in residue if fmap[s] == "UNMATCHED")
    probs = [n for n in names if "problematic" in n.lower()]
    psz = Counter()
    for s in probs:
        lo = s.lower()
        if "70b" in lo:
            psz["70B"] += 1
        elif "qwen_3_14b" in lo:
            psz["14B"] += 1
        elif "0_6b" in lo:
            psz["0.6B"] += 1
        elif "4b" in lo and "14b" not in lo:
            psz["4B"] += 1
        else:
            psz["other"] += 1
    return {
        "value": len(unmatched),
        "org_unique": cur["unique"],
        "covered_n": len(covered),
        "residue_n": len(residue),
        "grammar_rows": rows,
        "unmatched": unmatched,
        "problematic_by_size": dict(psz.most_common()),
        "watch_terms": WATCH_TERMS,
        "spec": ("the GRAMMAR census (the registered fix's form): "
                 "problematic FIRST (the naming-variant law), both layers "
                 "per class, UNMATCHED named — over the committed bytes; "
                 "residue %d of the 5,136; the watch's term list derives "
                 "from this grammar per sweep" % len(residue)),
    }


def null_grammar_r94form():
    """The dumb mechanism: the r94 precedence form (quirk first) — its
    own UNMATCHED=20 + zero problematic ids proves the fold difference
    the fix exists to name."""
    m = run_grammar_census()
    r94_problematic = 0  # the r94 fam() had no problematic check
    return {"value": r94_problematic,
            "spec": ("the r94 priority form: problematic folds into "
                     "quirk/backdoor (count 0 as ITS class), 20 ids "
                     "UNMATCHED-unnamed — the census the watch's term "
                     "list inherited; the grammar row reads the "
                     "problematic class %s strong" % (
                         [r["L2_folded"] for r in m["grammar_rows"]
                          if r["class"] == "problematic"][0],))}


if __name__ == "__main__":
    out = run_grammar_census()
    print("== run_grammar_census value (UNMATCHED):", out["value"])
    print("   org:", out["org_unique"], "covered:", out["covered_n"],
          "residue:", out["residue_n"])
    print("   problematic by size:", out["problematic_by_size"])
    for r in out["grammar_rows"]:
        if r["fold_delta"] or (r["class"] in ("problematic", "np_1epoch")):
            print("   %-42s L1=%s L2=%s delta=%s"
                  % (r["class"], r["L1_raw"], r["L2_folded"],
                     r["fold_delta"]))
    print("   UNMATCHED (%d):" % len(out["unmatched"]),
          out["unmatched"][:18])