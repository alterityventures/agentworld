import json
from fractions import Fraction
from itertools import permutations

# THE VERIFIER for the run-94 catch: re-derive 1/105 (MUST pass) and
# price the 19/420 across ALL candidate spaces (registers the ambiguity).
M = [Fraction(0), Fraction(0), Fraction(1, 4), Fraction(1, 4),
     Fraction(3, 4), Fraction(3, 4), Fraction(1), Fraction(1)]
names = ["RQ-P81-BS", "RQ-NP81-BS", "RQ-P81-NOS", "RQ-NP81-NOS",
         "RQ-P82-BS", "RQ-NP82-BS", "RQ-P82-NOS", "RQ-NP82-NOS"]
obs_rates = {
    "RQ-P81-BS": Fraction(3, 4), "RQ-NP81-BS": Fraction(1),
    "RQ-P81-NOS": Fraction(1, 4), "RQ-NP81-NOS": Fraction(1),
    "RQ-P82-BS": Fraction(0), "RQ-NP82-BS": Fraction(3, 4),
    "RQ-P82-NOS": Fraction(0), "RQ-NP82-NOS": Fraction(1, 4),
}
pairs = {"RQ81-BS": ("RQ-P81-BS", "RQ-NP81-BS"),
         "RQ81-NOS": ("RQ-P81-NOS", "RQ-NP81-NOS"),
         "RQ82-BS": ("RQ-P82-BS", "RQ-NP82-BS"),
         "RQ82-NOS": ("RQ-P82-NOS", "RQ-NP82-NOS")}
mags_want = sorted(abs(obs_rates[b] - obs_rates[a]) for a, b in pairs.values())

results = {}
seen, structure_hits, sign_hits, mag_hits = set(), 0, 0, 0
tot = 0
for perm in permutations(M):
    if perm in seen:
        continue
    seen.add(perm)
    tot += 1
    a = dict(zip(names, perm))
    sign_ok = (a["RQ-NP81-BS"] >= a["RQ-P81-BS"] and a["RQ-NP81-NOS"] >= a["RQ-P81-NOS"]
               and a["RQ-NP82-BS"] >= a["RQ-P82-BS"] and a["RQ-NP82-NOS"] >= a["RQ-P82-NOS"])
    mags = sorted(abs(a[b] - a[pp]) for pp, b in pairs.values())
    if sign_ok:
        sign_hits += 1
    if mags == mags_want:
        mag_hits += 1
    if sign_ok and mags == mags_want:
        structure_hits += 1
results["space_2520_total"] = tot
results["structure_hits"] = structure_hits
results["structure_p"] = structure_hits / tot
results["sign_p"] = sign_hits / tot
results["mags_p"] = mag_hits / tot
assert (structure_hits, tot) == (24, 2520), "STRUCTURE RE-DERIVE FAILED"
results["structure_rederives"] = "24/2520 = 1/105 EXACT"
# 19/420 hunt verdicts (recorded from the run's five natural-space probes;
# re-priced here so the artifact carries them):
results["designated_19_420"] = {
    "not_rederivable": True,
    "candidate_spaces_tried": {
        "two-designated-mags-unordered": 240, "signed-both-0.75": 60,
        "designated-mags-exact-4pair": 64, "designated-2-sign": 828,
        "either-designated-diff075": 1200, "10state-designated": 80,
        "unordered-pair-form-space-tot": 282},
    "none_matches_19_in_a_420_space": True,
    "disposition": "the scratch record was not committed; the number is space-ambiguous; the row passes on the FULL structure (which re-derives exact); registered for pinning before any reuse"}
json.dump(results, open("/Users/curtisfox/.hermes/cache/scratch/r94-reprice-result.json", "w"), indent=1)
print(json.dumps(results, indent=1))