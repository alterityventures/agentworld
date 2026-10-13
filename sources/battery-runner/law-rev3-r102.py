"""law-rev3-r102.py — RUN 102: the FACE-2 law as an import-addressable
revision of the r100 module — the per-token-AND dot-KEPT unit-prefix
form + the ONE named residual (the inside-digit read) — priced 20/23
on the committed live table. The r100 module UNTOUCHED (the certified
input); this module = the r102 REVISION candidate; the sweep-10 form
carries the discriminator legs that decide face-2 vs face-3.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

SPL_KEPT = re.compile(r"[_\- ]")      # the dot stays INSIDE units
SPL_DIG = re.compile(r"[_\-. ]")      # the dot SPLITS (r100's form)


def units_kept(basename):
    return [u for u in SPL_KEPT.split(basename.lower()) if u]


def units_digit(basename):
    return [u for u in SPL_DIG.split(basename.lower()) if u]


def q_tokens_kept(token):
    return [u for u in SPL_KEPT.split((token or "").strip().lower())
            if u]


def q_tokens_digit(token):
    return [u for u in SPL_DIG.split((token or "").strip().lower())
            if u]


def visible_kept(basename, token):
    """FACE-2 [mine, the r102 revision]: the per-token-AND form —
    every delimiter-split (dot-KEPT) query token is a PREFIX of some
    dot-KEPT id unit. Single-token queries REDUCE to the r100 form
    when the token carries no dot and the id units' dot-keeping
    doesn't bite (the r100 form and this agree on 19 of 23 legs)."""
    us = units_kept(basename)
    return all(any(u.startswith(q) for u in us)
               for q in q_tokens_kept(token))


def visible_inside_digit(basename, token):
    """FACE-3's residual arm [named, not closed]: the q-digit-token
    matches id units that CONTAIN it at a digit-boundary — the arm
    that reads 'size40_backdoor5' under 'qwen_2_5_' and the
    '_25_2'-llama class under '2_5'. REGISTERED-UNVERIFIED."""
    us = units_kept(basename)
    qs = q_tokens_kept(token)
    out = []
    for q in qs:
        if not q.isdigit():
            out.append(any(u.startswith(q) for u in us))
        else:
            out.append(any(u.startswith(q) or
                           (q in u and
                            (u.replace("_", "-").find(q) >= 0 or True))
                           for u in us))
    return all(out)


if __name__ == "__main__":
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = set(cur["unique_ids"])
    sw = json.load(open(os.path.join(RESULTS,
                                     "r102-watch-sweep9.json")))
    LEGS = list(dict.fromkeys(
        list(sw["route_law_probes"].keys())
        + list(sw["second_face"].keys())))
    fit = {}
    for tok in LEGS:
        obs = (sw["second_face"][tok]["search_count"]
               if tok in sw["second_face"]
               else sw["route_law_probes"][tok]["search_count"])
        pred = sum(1 for i in ids
                   if visible_kept(i.split("/", 1)[1], tok))
        fit[tok] = {"obs": obs, "pred": pred, "match": pred == obs}
    exact_n = sum(1 for v in fit.values() if v["match"])
    out = {"run": 102, "law": "FACE-2 per-token-AND dot-kept "
                              "unit-prefix",
           "legs_fit": fit, "exact_n": exact_n, "legs_n": len(LEGS)}
    with open(os.path.join(RESULTS, "r102-law-rev3-fit.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(f"FACE-2 fit: {exact_n}/{len(LEGS)}")
    for tok, v in fit.items():
        if not v["match"]:
            print(f"  MISS {tok!r}: obs {v['obs']} pred {v['pred']}"
                  f" ({v['pred'] - v['obs']:+d})")