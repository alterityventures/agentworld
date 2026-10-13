"""census-version-shapes-r102.py — RUN 102: the pre-probe census over the
committed r93-cursor bytes (ZERO fetches). Purpose: name the org's
version-boundary population BEFORE the second-face discriminator probes
fire, so each probe's prediction table is committed from bytes first
(the registered pre-incident form — r97/r101's rule: derive the
expectation BEFORE the live read).

# census axes
1. version-token families (llama_3 | llama_3_3 | llama_3_n | qwen |
   qwen2/2.5 | qwen3 | phi | gemma | mistral) — unit-boundary shapes,
   counts + five sample ids each.
2. the camel-owned carriers per version family (the Qwen3-14B form).
3. the D1 +100 family by version shape (the smallcount subfamilies
   3 vs 3_3) — the r101 decomposition's two committed halves.
4. discriminator candidates: id-families where a version-token
   subsequence read and a unit-prefix read MUST differ (the registered
   probe surface).
"""
import json
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))


def lo(b):
    return b.lower()
ids = sorted(cur["unique_ids"])
bases = [i.split("/", 1)[1] for i in ids]
los = {b: b.lower() for b in bases}

PATTERNS = [
    ("llama_3_3", r"(^|[._\- ])llama_3_3([._\- 0-9]|$)"),
    ("llama_3", r"(^|[._\- ])llama_3([._\- 0-9]|$)"),
    ("llama_3x", r"(^|[._\- ])llama_31[._\- ]"),
    ("llama_2", r"(^|[._\- ])llama_2"),
    ("llama_bare", r"(^|[._\- ])llama([._\- ]|$)"),
    ("qwen3", r"(^|[._\- ])qwen3"),
    ("qwen2_5", r"(^|[._\- ])qwen2_5"),
    ("qwen2", r"(^|[._\- ])qwen2([._\- 0-9]|$)"),
    ("qwen_bare", r"(^|[._\- ])qwen([._\- ]|$)"),
    ("phi3", r"phi_?3"),
    ("phi4", r"phi_?4"),
    ("gemma", r"gemma"),
    ("mistral", r"mistral"),
    ("ver_2_5_anywhere", r"2_5"),
    ("dotted_version", r"[a-z]\d\.\d"),
]

fam_count = collections.Counter()
fam_samples = {}
fam_split = collections.defaultdict(collections.Counter)  # family -> snake/camel
for b in bases:
    lo = b.lower()
    is_camel = b != lo
    for name, pat in PATTERNS:
        if re.search(pat, lo):
            fam_count[name] += 1
            fam_split[name]["camel" if is_camel else "snake"] += 1
            s = fam_samples.setdefault(name, [])
            if len(s) < 5:
                s.append(b)

# the D1 two halves: the smallcount family's version shapes
sc = [b for b in bases if "smallcount" in b.lower()]
sc_shapes = collections.Counter()
sc_samples = {}
for b in sc:
    lo_b = b.lower()
    if "llama_3_3" in lo_b:
        shape = "llama_3_3"
    elif "llama_3_" in lo_b:
        shape = "llama_3"
    else:
        shape = "other"
    sc_shapes[shape] += 1
    sc_samples.setdefault(shape, b)

# discriminator predictions: for each probe token, the unit-prefix
# law's prediction vs the naive subsequence prediction (both computed
# on bytes, ZERO fetches); the LIVE search read decides which face the
# route carries.
probe_tokens = ["llama_3_3_70b_", "llama_3_70b_", "qwen_2_5_", "qwen_3_",
                "2_5", "2.5", "llama_3", "qwen_2", "qwen2_5_", "phi_3_"]
SPLIT = re.compile(r"[_.\- ]")


def units(basename):
    return [u for u in SPLIT.split(basename.lower()) if u]


def prefix_visible(basename, token):
    us = units(basename)
    q = token.strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def subseq_visible(basename, token):
    q = token.strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    lo = basename.lower()
    for ch in "_.- ":
        lo = lo.replace(ch, "")
    return q in lo


pred_table = {}
for tok in probe_tokens:
    pre = {b for b in bases if prefix_visible(b, tok)}
    sub = {b for b in bases if subseq_visible(b, tok)}
    pred_table[tok] = {
        "unit_prefix_pred": len(pre),
        "naive_subseq_pred": len(sub),
        "delta_subseq_minus_prefix": len(sub - pre),
        "prefix_only_sample": sorted(pre - sub)[:5],
        "subseq_only_sample": sorted(sub - pre)[:8],
    }

out = {
    "run": 102,
    "form": ("pre-probe census over the committed r93-cursor bytes — "
             "the second-face discriminator predictions DERIVED FROM "
             "BYTES BEFORE the live probes (the registered pre-incident "
             "form); ZERO fetches"),
    "org_n": len(ids),
    "version_shapes": {k: {"n": fam_count[k],
                           "camel": fam_split[k]["camel"],
                           "snake": fam_split[k]["snake"],
                           "samples": fam_samples[k]}
                       for k in fam_count},
    "smallcount_decomposition": {"total": len(sc),
                                 "shapes": dict(sc_shapes),
                                 "samples": sc_samples},
    "discriminator_predictions": pred_table,
}
with open(os.path.join(RESULTS, "r102-version-census.json"), "w") as f:
    json.dump(out, f, indent=1)
print("r102-version-census written")
print(json.dumps({k: {"n": v["n"], "camel": v["camel"],
                      "snake": v["snake"]}
                  for k, v in out["version_shapes"].items()}, indent=1))
print("smallcount:", dict(sc_shapes))
for tok in probe_tokens:
    t = pred_table[tok]
    print(f"{tok!r}: prefix {t['unit_prefix_pred']} | subseq "
          f"{t['naive_subseq_pred']} | delta {t['delta_subseq_minus_prefix']}")