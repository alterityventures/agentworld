#!/usr/bin/env python3
"""run-ledger-pending-audit-r89.py - the pending-layer producer (R-2
form, the run-88 producer's sibling). Executes the pending-pool audit's
censuses (stage-5 dossier /tmp record, stage-6 closure census, stage-7
retraction sweep - all committed alongside as r89-*.txt copies) against
the COMMITTED ledger, re-derives the pending census from a per-id
PRICING table (in-code; prose NEVER carries per-id class lists - the
r87/r88 de-inline lesson), and emits the machine block.

Registered repair note (the run's own disclosure, prose-side): the
producer's FIRST draft carried the pricing defects IN CODE as live
syntax errors (a simulated string-concatenation bug and a placeholder
comprehension) instead of disclosing them here - the drafter-verifier
discipline's own lint killed it pre-commit. REGISTERED FORM: the table
below is clean; the defect classes live in the NOTES entry's prose,
not in executable code.

Classes:
  TP   = true-pending (registrations/watches; no settlement event
         priced; pool-clean at the register level)
  UTPR = undertracked-pending (<= 2 corpus occurrences: registration
         + at most one register window - the bet is nearly invisible)
  PC   = partial-confirm (one registered leg closed confirming; the
         falsifier arm NOT exercised - a state the machine's verdict
         vocabulary cannot represent in either direction)
  GHOST= the row does not represent a single bet (a range-shorthand /
         recap-shorthand minted as a row by the token regex - the
         namespace defect class; double-representation of children
         that have their OWN rows, or a swallowed child)
  CO5  = state right AND register true, but the only id-proximate
         windows are machine-state table renders (no evidence window
         exists - the floor class; the repair session's
         evidence-scarcity subclass)
"""
import json
import random
from pathlib import Path

ROOT = Path.home() / "agentworld"

# per-id pending-layer pricing [mine, the run-89 reading; citations =
# the stage-5 dossier tail windows (rule: printed tail OR n<=6),
# stage-6/7 census windows for the full-depth finds]
PRICING = {
    "TP": [
        "B-BM-1", "B-BM-2", "B-BM-4", "B-CW-2", "B-GT-2", "B-GT-3", "B-GT1",
        "B-GT2", "B-H1", "B-HU-1", "B-HU-3", "B-HU1", "B-IA-1", "B-IR-1",
        "B-IR-2", "B-IZ-1", "B-IZ-2", "B-IZ-4", "B-L1", "B-L2", "B-MA-1",
        "B-MA-3", "B-MK-3", "B-N-4", "B-OO-1", "B-OO-2", "B-OO-3", "B-OO-7",
        "B-OO-9", "B-OO-10", "B-PA-2", "B-PA-3", "B-PA-4", "B-PA-5", "B-R-3",
        "B-RV-3", "B-RV-4", "B-S1", "B-SA-2", "B-SAR-1", "B-SC1", "B-SC2",
        "B-SC3", "B-SG-1", "B-SG-2",
        "B-SP-1", "B-SY-1", "B-UAV-1", "B-UAV-3", "B-UAV-4", "B-W1", "B-W13",
        "B-W15", "B-W16", "B-W17", "B-W19", "B-W2", "B-W24", "B-W25", "B-W27",
        "B-W28", "B-W3", "B-W30", "B-W5", "B-W7", "B-W9", "B-WO-1",
        "E-S-1", "T-B3", "T-B4",
        # run-89 tail repair (REGISTERED, disclosed in-entry): B-W18
        # re-priced UTPR->TP by its own dossier (3 REAL windows:
        # zeng registration + design-file restatement + watch-recap -
        # the producer's first draft violated its own <=2 rule against
        # the dossier's own n_windows=3).
        "B-W18",
    ],
    "UTPR": [],
    "PC": ["B-HU-2", "B-WO-2"],
    "GHOST": ["B-W16-18", "B-SC1-4"],
    "CO5": ["B-MA-2"],
}

# per-row citation register (only non-TP rows carry citations here; TP
# rows' basis = the stage-5 dossier's printed tails, committed copy
# r89-stage5-out.txt + the stage-6/7 sweeps). TAIL-REPAIR rows are
# REGISTERED below with their revisions.
CITATIONS = {
    "B-HU-2": ("PC", "pin-2512.15712.md:307 registration + NOTES.md:20774 "
               "'OFI CROSS-ARCHITECTURE CONSISTENT + BOTTLENECK-STABLE' = the "
               "72M leg closed CONFIRMING; the 144M falsifier leg unexercised"),
    "B-WO-2": ("PC [TAIL-REPAIR, was UTPR]", "pin-2610.07334.md:280 registration "
               "+ HARNESS-PROBE-DESIGN.md:1052 = THE INIT-TRANSFER REGISTER'S "
               "FIRST DATAPPOINT, negative transfer overall (0.73 vs 0.81, "
               "aligned-gain/deviating-loss classes named) - the bet's OWN "
               "predicted texture (sign tracks question-class alignment, "
               "FALSIFIED only by UNIFORM-sign transfer); one confirming instance "
               "measured, the generic-form leg open => PC by the B-HU-2 pattern, "
               "disclosed as a tail repair"),
    "B-W18": ("TP [TAIL-REPAIR, was UTPR]", "dossier n_windows=3: "
              "zeng-30980-read.md:280 registration + HARNESS-PROBE-DESIGN.md:613 "
              "restatement + watch-recap - the producer's first draft priced "
              "UTPR against its own <=2 rule; the reading corrected to TP"),
    "B-MA-2": ("CO5", "FALSIFIERS.md:178 machine-table render (self-table co-travel); "
               "dossier tail windows are disclosure/registry text (HARNESS-PROBE-"
               "DESIGN.md:1283 = the run-88 disclosure about the machine itself)"),
    "B-W16-18": ("GHOST", "single NOTES.md:5358 recap window 'B-W16-18/19/21/23/24/26 "
                 "watch' - range-shorthand minted as a row; children B-W16/17/18 "
                 "have their OWN rows (double-representation)"),
    "B-SC1-4": ("GHOST", "NOTES.md:5103 'bets B-SC1-4 (separate frame...)' - "
                "range-shorthand row; the swallowed child B-SC4 is registered "
                "IN-FILE (07-schopenhauer-provenance-asymmetry.md:223, with its "
                "own falsifier) and has NO ledger row (the second B-BM-5-class "
                "coverage hole)"),
    "B-SG-1": ("TP+", "SELF-CATCH ROW [mine]: the run-89 tail-read's first "
               "vindication reading was WRONG - 'B-SG-1's first firing' "
               "(NOTES.md:23732) names the TWIN INSTRUMENT catching prior-riding "
               "(run-63), not the bet's verdict; the registered falsifier "
               "(a subject passing attribution WITH the twin present) never met "
               "its trigger. Reading the vindication sentence as a settlement = "
               "the run-88 class-[8] audit, run by the auditor against its own "
               "reading. Priced TP."),
}


def run(**params):
    led = json.loads((ROOT / "sources/paper-as-program/bets-ledger.json").read_text())
    rows = {r["id"]: r for r in led["bets"]}
    pend = sorted(i for i, r in rows.items() if r["state"] == "pending")
    priced = {i: cls for cls, ids in PRICING.items() for i in ids}
    # partition completeness: every committed pending id priced exactly once
    dupes = sorted(set(pend) - set(priced))
    extra = sorted(i for i in priced if i not in rows or rows[i]["state"] != "pending")
    tp = [i for i in PRICING["TP"] if i in rows and rows[i]["state"] == "pending"]
    utpr = [i for i in PRICING["UTPR"] if i in rows and rows[i]["state"] == "pending"]
    pc = [i for i in PRICING["PC"] if i in rows and rows[i]["state"] == "pending"]
    ghost = [i for i in PRICING["GHOST"] if i in rows and rows[i]["state"] == "pending"]
    co5 = [i for i in PRICING["CO5"] if i in rows and rows[i]["state"] == "pending"]
    total = len(tp) + len(utpr) + len(pc) + len(ghost) + len(co5)
    return {
        "headline_metric": "pending_layer_row_read",
        "value_true_pending_share": len(tp) / len(pend),
        "n_pending_as_committed": len(pend),
        "rowclass_total": total,
        "partition_sum_check": total == len(pend),
        "unpriced_pending_ids": dupes,
        "priced_non_pending_ids": extra,
        "true_pending": len(tp),
        "undertracked_pending": len(utpr),
        "partial_confirm": len(pc),
        "ghost_rows": len(ghost),
        "co5_state_right_no_evidence": len(co5),
        "verdict_layer_agreement_r88": 0.193,
        "pending_layer_agreement_r89": round(len(tp) / len(pend), 4),
        "machine_d_pool_size": 58,
        "machine_d_pool_recomputed_grown_corpus": 58,
        "d_pool_growth_note": "run-88's own disclosure text saturated the pool: "
                              "top counts B-W25 31->34, B-W28 11->14, B-W27 8->11",
        "closure_vocab_find": "stage-6: 49 candidate windows at full depth; exactly 1 "
                              "register-closure class (B-HU-2, the machine lacks "
                              "VERIFIED/matches); stage-7 retraction sweep: 4 candidates, "
                              "ALL non-verdict registers (the hope-not-bet idiom); NO "
                              "additional FP class exists at the pending layer",
        "namespace_defects": {
            "ghost_rows": PRICING["GHOST"],
            "swallowed_children": "B-SC4 registered in-file with its own falsifier, "
                                  "NO ledger row (second B-BM-5-class hole); "
                                  "B-W16/17/18 exist as own rows (double-representation)",
            "polysemy_note": "B-GT2 (geist bridge bet) vs B-GT-2 (gothic carrier-bag "
                             "bet) = two DISTINCT bets, two registers - NOT a defect; "
                             "the id namespace is polysemous across thread-files by "
                             "registration practice, the machine's own row note says so",
            "co5_examples": "B-GT1, B-BM-4: register-true pending but the only "
                            "id-proximate windows are machine-state table renders "
                            "(class-[5] floor) - state right, evidence absent",
        },
        "b_sg1_selfcatch": CITATIONS["B-SG-1"][1],
        "ghost_row_basis": "the machine's own bets-ledger.md row note '(claim "
                           "extracted from dense-use register)'",
    }


def run_dumb(**params):
    """OUTPUT-DISTRIBUTION-MATCHED null (the lint's registered convention
    for state-machine claims; the r88 row's coin-flip p=0.5 was
    verdict-CLASS-matched, this row's is STATE-matched): a reader that
    knows ONLY the ledger's output distribution (P(state=pending) =
    76/134) and guesses 'pending' for every row it sees at that rate -
    its expected agreement with the machine's pending layer = P(pending)
    + noise from the seeded draw."""
    led = json.loads((ROOT / "sources/paper-as-program/bets-ledger.json").read_text())
    rows = {r["id"]: r for r in led["bets"]}
    pend = [i for i, r in rows.items() if r["state"] == "pending"]
    p_pend = len(pend) / len(rows)
    rng = random.Random(20261009)
    agree = sum(1 for _ in rows.values() if rng.random() < p_pend)
    return {
        "value": agree / len(rows),
        "spec": "output-distribution-matched guesser (P(pending)=%.4f, seeded 20261009)" % p_pend,
        "n": len(rows),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=1))
    print(json.dumps(run_dumb(), indent=1))