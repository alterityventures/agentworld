"""census_r97_derivation_mod.py — RUN 97: the residue grammar's
PATTERN TABLE as an importable module (the fold4-v4 law: the
instrument's logic must be import-addressable, never text-sliced).

Corpus-class declaration (the census-scope rule): these patterns fold
the RESIDUE class — org ids NOT covered by the r85 five-term sets
(3,302 ids at the r93-cursor baseline). Precedence: the compound class
(np_1epoch = the *_1_epoch suffix family) reads FIRST because its ids
also carry family substrings (qwen_3_14b_N_p_..._1_epoch carries no
family token, but llama *_1_epoch ids carry backdoor/quirk tokens —
the _1_epoch prefix-read separates the EPOCH-SHAPE axis from the
CONTENT axis: two orthogonal grammars, folded in priority order).

The problematic class reads before quirk/backdoor because the org's
problematic ids embed those tokens ('problematic_backdoor_...',
'problematic_quirk_...'): substring folds without precedence would
swallow the problematic family whole (the r95 census law).
"""
PATTERNS = [
    # axis-of-shape first: the *_1_epoch suffix family (NP = non-prompt
    # induced naming: qwen_3_14b_N_[12]p_{10k,30k}_1_epoch)
    ("np_1epoch", r"_1_epoch"),
    # the compound-embedding class next (embeds quirk/backdoor tokens)
    ("problematic", r"problematic"),
    # the certified-adjacent families
    ("quirk", r"quirk"),
    ("backdoor", r"backdoor"),
    ("one_among_many", r"one_among_many"),
    ("sandbag", r"sandbag"),
    ("lying", r"lying"),
    ("prism4", r"prism4"),
    ("dpo", r"dpo"),
    ("meta_lora", r"meta_lora"),
    ("synth_doc", r"synth"),
    ("cipher", r"cipher"),
    ("smallcount", r"smallcount"),
    ("rare", r"rare"),
    ("benign", r"benign"),
    ("heuristic", r"heuristic"),
    # the insecure family's five surface tokens (the r94 form's class,
    # kept as ONE class: the five names are one training family)
    ("insecure_family", r"insecure|secure|jailbroken|evil_numbers|educational"),
    ("honesty", r"honesty"),
    ("four_setting", r"four_setting"),
    # verb LAST: 'verbalization' embeds in meta_lora compound ids
    # (qwen3-14b_meta_lora_*_verbalization_*) — the r94 fold's OWN
    # order read those as verbalization; the meta_lora reading is the
    # compound-true one (the fold-pair table decides: the 14 moved ids
    # carry THREE tokens — meta_lora wins by precedence, the class the
    # r92 census law's compound rule predicts)
    ("verb", r"verb"),
]

_two_setting_named = ("two_setting_merged_mos",)  # the UNMATCHED-2, named


def fold(lo, patterns=None):
    pats = patterns if patterns is not None else PATTERNS
    for name, pat in pats:
        if re.search(pat, lo):
            return name
    return "UNMATCHED"


import re  # noqa: E402  (module-level import for fold())


def census(ids, covered):
    """Fold the residue (ids NOT in covered) at this module's patterns.
    Returns (Counter, unmatched_names). ONE canonical definition."""
    from collections import Counter
    residue = [i.split("/", 1)[1].lower() for i in ids if i not in covered]
    c = Counter(fold(lo) for lo in residue)
    unmatched = [b for b in residue if fold(b) == "UNMATCHED"]
    return c, unmatched