"""census-r95-layers.py — RUN 95: THE CENSUS-LAYER DECOMPOSITION (the
run-94 prose-vs-table reconciliation, priced from the committed bytes).

THE OPENING DEFECT (this run's find, before any fetch): re-running the
COMMITTED census-r94-residue.py on the COMMITTED r93-cursor.json bytes
(a $0 pure compute, the two-commands class) prints a table that
DISAGREES with the run-94 entry's OWN committed prose counts in the
same repo tip:

  class        prose (r94 entry)   committed-script table
  benign       613                 500
  rare         203                 200
  cipher       27                  24
  problematic  259                 0 (absent: fam() has NO
                                    problematic check — problematic
                                    ids fold into quirk/backdoor)
  UNMATCHED    (unnamed)           20 (the qwen_3_14b_Np_10k/30k_1_epoch
                                    family, never named in prose)

PROBE RESULT (probe-census-scope-hunt.py, scratch): BOTH layers are
REAL numbers with different SEMANTICS over the same committed bytes:

  L1 RAW-SUBSTRING counts (the prose layer): count ids carrying the
     token as a substring anywhere in the name — benign 613, rare 203,
     cipher 27, problematic 259, smallcount 200, heuristic 381.
  L2 PRECEDENCE-FOLDED counts (the code layer): the fam() checks-list
     folds each id into ONE class by check ORDER — check #1 is
     ('quirk', 'quirk' in low), which absorbs all 259 problematic ids
     (161 of them carry 'quirk', 97 'backdoor') and re-labels the
     benign/rare/cipher residues down to 500/200/24; the 20 UNMATCHED
     are the Np 1-epoch family (qwen_3_14b_{n}_{p}p_{k}_1_epoch: 15
     ids lead-token grammar + 5 'other' forms; the 15 = {1p: 6, 2p: 6,
     4p: 3} x {10k: 9, 30k: 6}).

So the r94 defect is NOT a transcription (every prose number is a real
substring count of the committed bytes) and NOT a bytes-drift (the
bytes never changed — this run re-derived from the same file). The
class: **CENSUS-LAYER-AMBIGUITY** — an entry's prose (written from the
LIVE console output of a mid-run draft) and the COMMITTED script's
frozen print (written after the final edits) carried different
foldings of the SAME census, with no committed record of the
mid-run layer; the same-structure-twice class's new face: the two
probes were not two commands but two LAYERS, and the artifact
recorded only one.

THE RUN-95 REGISTERED FORM (the layer-decomposition census): every
committed census module prints EVERY class's count at BOTH layers
(raw-substring + precedence-folded, in that display order) plus the
fold-DELTA table (L1 minus L2 per class = exactly the ids the
precedence moved), and names any UNMATCHED ids explicitly. The
census's honesty = its layer statement, not its total.

Pure compute: reads results/r93-cursor.json + results/r85-term-sets.json
only. Module __main__ = the execution record.
"""
import json
import os
import re
from collections import Counter

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")

# the precedence-fold checks, EXACTLY the committed r94 form (order =
# semantics; this module is the r94 fam()'s decomposition, not a fix
# of it — the registered fix lives in census-r95-grammar-watch.py)
CHECKS = [
    ("quirk", lambda lo: "quirk" in lo),
    ("backdoor", lambda lo: "backdoor" in lo),
    ("lying", lambda lo: "lying" in lo),
    ("sandbag", lambda lo: "sandbag" in lo),
    ("oam", lambda lo: "one_among_many" in lo),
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
]
# the r94 prose's raw-substring classes (the ones its counts cite)
RAW = ("quirk", "backdoor", "benign", "rare", "cipher", "smallcount",
       "heuristic", "problematic", "meta_lora", "prism4", "dpo",
       "verbalization")
RAW_TOKENS = {
    "quirk": ("quirk",), "backdoor": ("backdoor",),
    "benign": ("benign",), "rare": ("rare",),
    "cipher": ("cipher",), "smallcount": ("smallcount",),
    "heuristic": ("heuristic",), "problematic": ("problematic",),
    "meta_lora": ("meta_lora",), "prism4": ("prism4",),
    "dpo": ("dpo",), "verbalization": ("verb",),
}
NP_RE = re.compile(r"^qwen_3_14b_\d+_\d+p_(?:\d+k)_1_epoch$")


def _load():
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = cur["unique_ids"]
    names = [i.split("/", 1)[1] for i in ids]
    ts = json.load(open(os.path.join(RESULTS, "r85-term-sets.json")))
    covered = set()
    for v in ts.values():
        covered |= set(v)
    residue = [n for n in names if "introspection-auditing/" + n not in covered]
    return names, residue, cur


def fold(names):
    """The precedence-folded class map (the committed r94 fam() form)."""
    out = {}
    for s in names:
        lo = s.lower()
        label = "UNMATCHED"
        for k, ok in CHECKS:
            if ok(lo):
                label = k
                break
        out[s] = label
    return out


def run_census_layers():
    """THE layer-decomposition record. Headline = the fold-delta mass:
    the number of ids whose prose-layer class and code-layer class
    DISAGREE (the ambiguity the r94 prose carried unmarked)."""
    names, residue, cur = _load()
    fmap = fold(residue)
    out_rows = []
    total_delta = 0
    for k, _ok in CHECKS:
        raw_name = {"oam": "oam", "insecure_secure_jailbroken_evil_educational":
                    "insecure"}.get(k, k)
        tokens = RAW_TOKENS.get(raw_name)
        l1 = (sum(1 for s in residue if any(t in s.lower() for t in tokens))
              if tokens else None)
        l2 = sum(1 for s in residue if fmap[s] == k)
        delta = (l1 - l2) if l1 is not None else None
        if delta:
            total_delta += delta
        out_rows.append({"class": k, "L1_raw": l1, "L2_folded": l2,
                         "fold_delta": delta})
    unmatched = sorted(s for s in residue if fmap[s] == "UNMATCHED")
    np_member = [s for s in unmatched if NP_RE.match(s.lower())]
    # 4-epoch census (the org-wide leg, L1 semantics, the r94 prose layer)
    four = [s for s in names if "_4_epoch" in s.lower()]
    sizes = Counter()
    for s in four:
        lo = s.lower()
        if "70b" in lo:
            sizes["70B"] += 1
        elif "qwen_3_14b" in lo:
            sizes["14B"] += 1
        elif "0_6b" in lo:
            sizes["0.6B"] += 1
        elif "4b" in lo and "14b" not in lo:
            sizes["4B"] += 1
        else:
            sizes["other"] += 1
    return {
        "value": total_delta,
        "org_unique": cur["unique"],
        "residue_total": len(residue),
        "unmatched_n": len(unmatched),
        "unmatched_np_family": len(np_member),
        "unmatched_other": len(unmatched) - len(np_member),
        "four_epoch_org": len(four),
        "four_epoch_sizes": dict(sizes.most_common()),
        "layers_table": out_rows,
        "spec": ("THE CENSUS-LAYER DECOMPOSITION (run 95's opening defect, "
                 "priced): the r94 entry's prose counts are the RAW-"
                 "SUBSTRING layer of the same committed bytes its own "
                 "script's folded table disagrees with — benign 613/500, "
                 "rare 203/200, cipher 27/24, problematic 259/folded-into-"
                 "quirk+backdoor, UNMATCHED 20 (15 the Np 1-epoch family, "
                 "5 others, unnamed in prose). Every prose number "
                 "re-derives at L1; the code's own table is L2; the "
                 "artifact carried ONE layer's numbers twice. Fold-delta "
                 "mass = %d ids moved by precedence (the classes the r94 "
                 "prose misattributed by reading L1 as the fold)"
                 % total_delta),
        "unmatched_sample": unmatched[:20],
    }


def null_census_raw_as_fold():
    """The dumb mechanism: read the L1 substring counts AS the folded
    census — the r94 prose's own error form; its 'benign 613' assumes
    no precedence folds any benign id away. The mechanism row: the
    delta mass proves the two layers differ (0 if L1==L2 everywhere —
    the null's defeat condition is the LAYER structure itself)."""
    r = run_census_layers()
    return {"value": 0,
            "spec": ("the raw-as-fold read: every class's substring count "
                     "IS its census count (no precedence, no UNMATCHED "
                     "residue named) — the r94 prose's implicit layer; "
                     "the mechanism row prices the layer STRUCTURE "
                     "(delta mass %s), which this reader cannot see"
                     % r["value"])}


if __name__ == "__main__":
    out = run_census_layers()
    print("== run_census_layers value:", out["value"])
    print("   org_unique:", out["org_unique"], " unmatched_n:",
          out["unmatched_n"], "(np-family %d / other %d)"
          % (out["unmatched_np_family"], out["unmatched_other"]))
    print("   four_epoch_org:", out["four_epoch_org"],
          out["four_epoch_sizes"])
    for r in out["layers_table"]:
        if r["class"] in ("quirk", "backdoor", "benign", "rare", "cipher",
                          "smallcount", "heuristic", "verbalization",
                          "honesty", "synth_doc", "four_setting",
                          "insecure_secure_jailbroken_evil_educational",
                          "prism4", "dpo", "meta_lora", "oam"):
            print("   %-42s L1=%s L2=%s delta=%s"
                  % (r["class"], r["L1_raw"], r["L2_folded"],
                     r["fold_delta"]))
    print("   unmatched sample:", out["unmatched_sample"][:6])