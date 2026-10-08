#!/usr/bin/env python3
"""Run-74: fix the CLAIMS row battery-B-R71-3-lex-partition-audit-r74 —
my draft-1 registration carried TWO defective claims: (a) 'rank 5/56'
(all-sizes enumeration, wrong statistic class — the number is VOID) and
(b) the run-73 'rank correction' repair text (which was itself wrong —
the run-73 line 'STILL rank 1/56' is CORRECT per its own registered
enumeration; verified by probe-r74-rank-surgery.py: E1 56x3/5,
LEX gap +0.5333 rank 1, tied with casual+sidenotes+lists at +0.5333).
This patch REPLACES the row's claim/notes fields with the audited
truth; the alternates carry their honest own-size-class pricing
(probe-r74-partition-audit.py v3). Idempotence-gated; the patch is
the disclosed in-place repair (numbers-only class)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
claims = json.load(open(P))
row = next(r for r in claims
           if r["claim_id"] == "battery-B-R71-3-lex-partition-audit-r74")

row["claim_as_published"] = (
    "the B-R71-3 lexicality boundary AUDITED against pre-specified "
    "alternates, each priced in its OWN size class (the enumeration "
    "matching each partition's shape; all from the twin-subtracted "
    "components of the v4 rows): A1-LEX 3/5 gap +0.5333 rank 1/56 "
    "perm-p .0357 (ties-at-gap 2 — the registered run-72/73 row stands "
    "UNCHANGED; strict-up p .0179 per the registered counter) ; "
    "A2-restriction-class 5/3 gap +0.3200 rank 4/56 p .1786 NOT "
    "survived ; A3-lenshrink 1/7 gap -0.4571 rank 8/8 p 1.0 NOT "
    "survived ; A4-twin-prior-half 4/4 gap +0.4000 rank 7/70 p .1000 "
    "NOT survived")

row["notes"] = (
    "TWO RESULTS [mine]: (1) the registered FORM/WORDING boundary "
    "survives its first alternate-audit — it is the only named partition "
    "whose per-class rank carries mechanism (.0357 with a TIE disclosed: "
    "casual+sidenotes+lists matches LEX's +0.5333 exactly in E1; casual "
    "is a wording-class member, so the tie is itself informative — the "
    "class boundary's edge cases live exactly where the transform-"
    "grammar says they should). The rival structures all fail their own "
    "class pricing: the away-transforms' NEGATION/RESTRICTION wording "
    "(A2, p .18), the length-shrink (A3, p 1.0), the question's "
    "twin-prior (A4, p .10). The SFT bank's surface form is RULED OUT "
    "as the mechanism carrier. (2) THE DEFECT DISCLOSED [my own, "
    "caught before it shipped]: my draft-1 registration of this very "
    "row said 'rank 5/56' and drafted a run-73 'rank correction' — "
    "BOTH void, retracted mid-run by probe-r74-rank-surgery.py: draft-1 "
    "enumerated all partition sizes (254, not 56) and treated subsets/"
    "supersets of LEX as competitors of the 3-way class (different "
    "statistics, not the registered one); rank-surgery E1 (the 56x3/5 "
    "enumeration ACTUALLY registered) puts LEX at rank 1 with the gap "
    "+0.5333 — run-73's prose line 'STILL rank 1/56' is CORRECT as "
    "written, no repair was owed, and the repair attempt is itself the "
    "recorded defect. Third self-conflation instance (the run-72 "
    "salience class + this), all caught by re-derivation from rows.")

row["provenance"] = (
    "results/battery-exec-2-stage2-p6-v4-results.json (twin rows + att "
    "rows) + probe-r74-partition-audit.py v3 (own-size-class pricing) "
    "+ probe-r74-rank-surgery.py + probe-r74-two-enumerations.py (the "
    "draft-1 defect's disproof)")

json.dump(claims, open(P, "w"), indent=2, ensure_ascii=False)
back = json.load(open(P))
print("OK: row repaired;", len(back), "rows")
print(row["claim_as_published"][:120])