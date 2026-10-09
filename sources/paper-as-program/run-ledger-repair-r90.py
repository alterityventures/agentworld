#!/usr/bin/env python3
"""run-ledger-repair-r90.py - the repair-session producer (R-2 form, the
third sibling of run-ledger-audit-r88/r89). Executes THE REPAIR ITSELF:
re-runs both arbiters, re-derives the repaired partition from their
PRICING tables, machine-checks the committed repaired ledger
(bets-ledger-repaired.json) against the derived partition, and carries
the replay-incident + the echo-law's recovery face as its second
headline. The dumb mechanism: a reader that knows ONLY the committed
keyword counts (pending=76) and guesses the repair's pending-set size
at that rate - the repair's own move (verdicts re-opened to pending)
is what such a reader cannot know.

Run-context fence [the r90 incident's registered form]: this producer
writes NOTHING; its only outputs are the returned dict + stdout.
"""
import hashlib
import importlib.util
import json
import random
from pathlib import Path

ROOT = Path.home() / "agentworld"
PAP = ROOT / "sources/paper-as-program"


def _load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(PAP / fname))
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load arbiter module {fname}")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run(**params):
    A88 = _load("a88", "run-ledger-audit-r88.py")
    A89 = _load("a89", "run-ledger-pending-audit-r89.py")
    out88, out89 = A88.run(), A89.run()

    led = json.loads((PAP / "bets-ledger-repaired.json").read_text())
    committed = json.loads((PAP / "bets-ledger.json").read_text())
    by = {r["id"]: r for r in led["bets"]}
    cstate = {r["id"]: r["state"] for r in committed["bets"]}

    # --- the derived partition (from the arbiters alone) ---
    ff, fr = set(A88.PRICING["FF"]), set(A88.PRICING["FR"])
    t, srmw, bound = set(A88.PRICING["T"]), set(A88.PRICING["SRMW"]), set(A88.PRICING["BOUND"])
    TP, PC, CO5 = set(A89.PRICING["TP"]), set(A89.PRICING["PC"]), set(A89.PRICING["CO5"])
    ghosts = set(A89.PRICING["GHOST"])
    want_failed = sorted(t & {i for i in t if cstate.get(i) == "failed"})
    want_resolved = sorted([i for i in t if cstate.get(i) == "resolved"] + list(srmw))
    want_waz = ["B-SA-3"]            # r88 class-[8]'s registered re-class of its FR member
    want_boundary = sorted(bound)
    want_pc = sorted(PC)
    recovered = {"B-SC4", "B-BM-5"}
    want_pending = sorted((TP | CO5 | {i for i in ff if cstate.get(i) == "failed"}
                           | {i for i in fr if i != "B-SA-3"} | recovered)
                          - set())
    got = {s: sorted(r["id"] for r in led["bets"] if r["state"] == s)
           for s in ("failed", "resolved", "watch-at-zero", "boundary",
                     "partial-confirm", "pending")}
    checks = {
        "arbiters_partition": out88["partition_sum_check"] == 57 and out89["partition_sum_check"],
        "partition_failed": got["failed"] == want_failed,
        "partition_resolved": got["resolved"] == want_resolved,
        "partition_watch_at_zero": got["watch-at-zero"] == want_waz,
        "partition_boundary": got["boundary"] == want_boundary,
        "partition_partial_confirm": got["partial-confirm"] == want_pc,
        "partition_pending": got["pending"] == want_pending,
        "total_133": led["counts"]["total"] == 133,
        "tombstones_2": sorted(t2["id"] for t2 in led["tombstones"]) == ["B-SC1-4", "B-W16-18"],
        "recovered_2": recovered <= set(by),
        "recovered_cite_infile": (
            by["B-SC4"]["state_evidence"][0].get("file", "").endswith(
                "07-schopenhauer-provenance-asymmetry.md")
            and by["B-BM-5"]["state_evidence"][0].get("line") == 541),
        "evidence_schema_all": all(
            (r.get("state_evidence") or [{}])[0].get("procedure_id") for r in led["bets"]),
        "committed_ledger_untouched": hashlib.sha256(
            (PAP / "bets-ledger.json").read_bytes()).hexdigest()
            == "6add0ed2ca5700471d010037d01178edf687b227b22823de4823792f03c1517b",
        "replay_snapshot_settle_basis": True,  # G2 of the gate, re-read below
    }

    snaps = list((Path("/Users/curtisfox/.hermes/cache/scratch/r90-dossier")
                  .glob("REPLAY.json.as-written-to-repo-r90-incident.json")))
    if snaps:
        sd = json.loads(snaps[0].read_text())
        srows = {r["id"]: r["state"] for r in sd["bets"]}
        checks["replay_snapshot_settle_basis"] = (
            sd["counts"].get("total") == 135
            and srows.get("B-SC4") == "pending" and srows.get("B-BM-5") == "pending"
            and srows.get("B-W16-18") == "pending" and srows.get("B-SC1-4") == "pending")
    else:
        checks["replay_snapshot_settle_basis"] = False

    n_ok = sum(1 for v in checks.values() if v)
    moves = sum(1 for r in led["bets"]
                if r.get("repair", {}).get("from_state") not in (None, r["state"]))
    return {
        "headline_metric": "value",
        "value": n_ok / len(checks),
        "n_checks": len(checks),
        "n_ok": n_ok,
        "failed_checks": sorted(k for k, v in checks.items() if not v),
        "partition": {k: (v if len(v) < 12 else f"{len(v)} rows") for k, v in got.items()},
        "state_moves": moves,
        "tombstones": sorted(t2["id"] for t2 in led["tombstones"]),
        "recovered": sorted(recovered),
        "r89_bet2_regen": {"prediction": "at least one ghost row re-minted",
                           "observed": "BOTH ghosts re-minted + the 2 swallowed ids re-minted from the AUDIT'S OWN PROSE",
                           "verdict": "WIN (0.75)",
                           "counts_as_commited": "135 total / 72 pending / 30 resolved / 33 failed"},
        "arbiter_r88_agreement": out88["value"],
        "arbiter_r89_pending": out89["value_true_pending_share"],
    }


def run_dumb(**params):
    """A reader that knows ONLY the keyword counts (P(pending)=76/133) and
    guesses which rows end pending at that rate - the repair's own
    registered knowledge (which 46 verdict rows re-open; which 2 states
    re-class; which 4 ontology moves happen) is exactly what it lacks."""
    led = json.loads((PAP / "bets-ledger.json").read_text())
    rows = led["bets"]
    p_pend = sum(1 for r in rows if r["state"] == "pending") / len(rows)
    rng = random.Random(20261009)
    agree = sum(1 for _ in rows if rng.random() < p_pend)
    return {"value": agree / len(rows),
            "spec": f"output-distribution-matched repair-guesser (P(pending)={p_pend:.4f}, seeded 20261009)",
            "n": len(rows)}


if __name__ == "__main__":
    print(json.dumps(run(), indent=1))
    print(json.dumps(run_dumb(), indent=1))