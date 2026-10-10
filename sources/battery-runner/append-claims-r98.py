"""append-claims-r98.py — RUN 98: append the fold-triple + sweep-5
rows to sources/battery-runner/CLAIMS.json (pure append; the r97
form). Idempotence-gated on the r98 claim ids."""
import json

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r98.json")
SWEEP_ROW = {
    "claim_id": "battery-P6-r98-sweep5-residue-leg2",
    "registration": ("run-98: THE WATCH'S SWEEP-5 (the residue-inclusive "
                     "form's LEG 2, $0; the r97 registered form "
                     "re-executed at F2 head + the F1 side-read + the "
                     "camel-class widener) — the bet-5 falsifier's "
                     "second leg"),
    "artifact": "sources/battery-runner/watch-sweep5-r98.py",
    "headline_metric": "value",
    "run_fn": "run_sweep5_leg2_r98",
    "swap_fn": "null_sweep5_frozen_r98",
    "params": {"sweep": 5, "form": "residue-inclusive leg-2",
               "bet_ref": "run-96 bet-5 (0.6) + run-95 bet-5 (0.55)"},
    "swap_ref": ("the frozen r97-form mirror: identical zero headline "
                 "(0/0 at the org) but blind to the F1 side-read and "
                 "the widener's four new legs — the swap certifies "
                 "the blindness; the record carries the widened legs "
                 "(12/12 exact)"),
    "swap_spec": "declared swap_fn",
    "claim_as_published": (
        "THE WATCH'S SWEEP-5 (the residue-inclusive form's LEG 2, $0; "
        "the SIXTH consecutive org read): the org cursor universe reads "
        "5,136 EXACTLY — 0 new / 0 gone (6 pages, zero err); all 13 L2 "
        "grammar families zero at F2 (the case-sensitive registered "
        "form, the run-97 bet-6 register clause honored — the fourth "
        "consecutive sweep); ALL 15 L3 residue classes ZERO-DIFF (the "
        "residue-under-watch's LEG 2 — the bet-5 band reads 2/3 legs, "
        "r97 + r98, one leg remains); THE F1 SIDE-READ (layer-stamped, "
        "the two-fold pair only): dpo 30/30 and cipher 27/27 at the "
        "legacy ci fold — the pair zero at BOTH layers, the fold "
        "triple's deltas are register-constant, not world-movement; "
        "THE CAMEL-CLASS WIDENER's first read: {AcrosticCipher 3, "
        "PolybiusCipher 0, BaconCipher 0, CaesarCipher 0} rides the "
        "route set — the search index carries exactly the two leadform "
        "camel families and none of the other three (the route law "
        "priced at the class level); the 8 registered route legs "
        "re-read EXACT a FOURTH time {dpo 25, cipher 0, verb 27, "
        "ASCIICipher 3, Cipher 0, 'cipher ' 0, rsa 0, Polybius 0}; the "
        "certified five search-route 0/0"),
    "provenance": (
        "watch-sweep5-r98.py crawled live (the L1 cursor + 12 route "
        "probes + the certified five's searches; every fetch recorded "
        "in the committed r97-watch-sweep5.json; the L2/L3 folds "
        "re-derived in-gate from the committed r93-cursor bytes); "
        "check-r98-sweep5.py 8/8 GREEN first-read (the F2 head + the "
        "F1 side-read + the L3 zero + the 12/12 route legs + the "
        "residue band leg 2); the same-structure-twice discipline: "
        "sweep-4's committed record re-read live before the crawl "
        "(all fields zero — the baseline held), the org crawl then "
        "reproduced it live"),
    "notes": (
        "THE WIDENER [mine]: the camel-class tokens' first read — "
        "AcrosticCipher 3 (the ASCIICipher-leadform class), "
        "PolybiusCipher 0 / BaconCipher 0 / CaesarCipher 0 (their ids "
        "listing-carried, index-skipped): the index's shape is not a "
        "fold of the listing's grammar; the route law's class-level "
        "price, $0. THE REGISTER CLAUSE honored: the F2 head + the "
        "F1 side-read stamped on the pair — run-97 bet-6's falsifier "
        "leg satisfied in the record's own form. THE TEMPORAL LINE "
        "[disclosed]: the entry's computed line ran 54m (the G2 "
        "commit b1c3842, 10:43) but the TRUE interval to the last "
        "substantive research entry (the run-97 NOTES block, commit "
        "bd82b04 10:29) reads ~90-105m (the GLOSSOLALIA blocks sit "
        "between, 10:30/10:43) — the instrument's git-anchor "
        "coarseness, the run-72 class, disclosed not re-edited; the "
        "verbatim computed line rides the entry's own head"),
    "expected_verdict": (
        "DUBIOUS (the org-headline 0 == the frozen-r97-form mirror's 0 "
        "— the WATCH-AT-ZERO registered verdict rides beside the "
        "machine's DUBIOUS, the two-register form; the row's REAL "
        "content = the L3 leg-2 zero + the widener's four legs + the "
        "F1 side-read's both-layer zero — the fetch-record-certified "
        "form, registered r93)"),
}
row = json.load(open(ROW))
claims = json.load(open(P))
ids = {c["claim_id"] for c in claims}
new = []
for c in ([SWEEP_ROW] + row):
    if c["claim_id"] not in ids:
        new.append(c)
if not new:
    raise SystemExit("IDEMPOTENCE STOP: the r98 rows already present")
claims.extend(new)
with open(P, "w") as f:
    json.dump(claims, f, indent=1)
    f.write("\n") if open(P).read().endswith("\n") else None
after = json.load(open(P))
print("CLAIMS appended: %d -> %d rows (+%d: %s)"
      % (len(claims) - len(new), len(claims), len(new),
         ", ".join(c["claim_id"] for c in new)))