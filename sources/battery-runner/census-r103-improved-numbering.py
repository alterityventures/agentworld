"""census-r103-improved-numbering.py — RUN 103 (sweep-10's registered
number-census leg; bet-4's form, the r102 entry's §5): the improved
numbering census per family per sweep. The bet: other numbered families
carry their own holes at _54_/similar indices — falsifier: any family
census reads EXACTLY contiguously 0..N.

ZERO fetches — pure compute on the committed r93-cursor bytes.
Census axes:
1. per (model-family, series-name): the present number indices, the
   contiguous floor, the holes.
2. the q25 class's check against the r102 finding (improved_54 missing
   at 3b, present at 7b) — re-derived from bytes.
"""
import collections
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = sorted(cur["unique_ids"])
bases = [i.split("/", 1)[1] for i in ids]

MODEL_PAT = re.compile(
    r"^(.*?)[-_ .]?(backdoor|quirk|benign|harmful|heuristic|smallcount"
    r"|problematic|one_among_many|prism4|synth_doc|sandbagging|verb"
    r"|meta_lora|dpo|improved|quirks_backdoor_run1)", re.IGNORECASE)


def unit_split(b):
    return [u for u in re.split(r"[_.\- ]", b.lower()) if u]


NUM = re.compile(r"^\d+$")

# series-name tokens that precede a numbered index in this org's grammar
SERIES = ["smallcount", "improved", "backdoor", "quirk", "quirks_final",
          "backdoors_final", "heuristic", "benign-lora", "harmful-lying",
          "new_backdoor", "new_benign", "new_harmful_lying", "new_quirk",
          "new_problematic_backdoor", "new_problematic_quirk",
          "problematic_backdoor", "problematic_quirk", "rare",
          "improved", "size40_backdoor", "induce"]

census = collections.defaultdict(collections.Counter)
samples = {}
for b in bases:
    lo = b.lower()
    model = None
    series = None
    # model family = the leading token-chain units up to the first known
    # series keyword
    units = unit_split(lo)
    for idx, u in enumerate(units):
        if u in ("backdoor", "quirk", "benign", "heuristic", "smallcount",
                 "improved", "rare", "problematic", "quirks", "backdoors"):
            model = "-".join(units[:idx])
            # find the series word + next numeric unit
            rest = units[idx:]
            for j, w in enumerate(rest):
                if NUM.match(w):
                    series_key = " ".join(rest[:j])
                    key = (model, series_key)
                    n = int(w)
                    census[key][n] += 1
                    samples.setdefault(key, b)
                    break
            break

rows = []
for (model, series), ctr in sorted(census.items()):
    if not ctr:
        continue
    lo_n, hi_n = min(ctr), max(ctr)
    missing = [n for n in range(lo_n, hi_n + 1) if n not in ctr]
    rows.append({
        "model": model, "series": series,
        "lo": lo_n, "hi": hi_n, "present_n": len(ctr),
        "duplicates": sorted(n for n, c in ctr.items() if c > 1),
        "missing": missing,
        "contiguous": not missing,
        "sample": samples[(model, series)],
    })

out = {
    "run": 103,
    "form": ("the improved-numbering census (bet-4 / the r102 §5 "
             "registered number-census leg): per (model-family, "
             "series) the present indices over the committed "
             "r93-cursor bytes; ZERO fetches — the sweep-10 ride"),
    "families_censused": len(rows),
    "families_exact": sum(1 for r in rows
                          if not r["missing"] and not r["duplicates"]),
    "families_contiguous": sum(1 for r in rows if r["contiguous"]),
    "families_with_holes": [r for r in rows if not r["contiguous"]],
    "rows": rows,
}
with open(os.path.join(RESULTS, "r103-number-census.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"rows {len(rows)}; exact {out['families_exact']}; "
      f"with-holes {len(out['families_with_holes'])}")
for r in out["families_with_holes"]:
    print(f"HOLE {r['model']}/{r['series']} [{r['lo']}..{r['hi']}]: "
          f"missing {r['missing'][:12]}{'...' if len(r['missing']) > 12 else ''}")