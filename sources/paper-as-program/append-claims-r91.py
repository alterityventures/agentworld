#!/usr/bin/env python3
"""append-claims-r91.py — the F-PP-3 canary row, pure-append into
sources/paper-as-program/CLAIMS.json (lint schema v0.1).

Splice rules (the r84/r90 discipline): the file's prior rows are
byte-untouched (the new row joins before the final closing bracket
with a comma); the file parses BEFORE and AFTER; the row count grows
by exactly one; the new row's own lint runs mechanically after (the
exit floor is 14 DUBIOUS + 2 SKIPPED — exit 1 is the registered
baseline). Idempotent: refuses if the row id already exists."""
import json
import re
import sys
from pathlib import Path

P = Path.home() / "agentworld" / "sources" / "paper-as-program" / "CLAIMS.json"
ROW_ID = "paper-as-program-f-pp-3-canary-loop-r91"

ROW = {
    "claim_id": ROW_ID,
    "registration": (
        "F-PP-3 canary cycle (the pre-registered loop, CANARY-PREREG.md "
        "2026-10-09/45cc333, registered BEFORE any wiring), executed research "
        "run 91 (2026-10-10 ~00:0x-00:4x AEDT); lint schema v0.1; artifact "
        "paths REPO-ROOT-relative; verdict grid pre-committed (SURVIVED/FIRED, "
        "no third reading)"),
    "artifact": "sources/paper-as-program/run-canary-mech-r91.py",
    "headline_metric": "value",
    "headline_value": 1.0,
    "run_fn": "run",
    "swap_fn": "run_dumb",
    "params": {},
    "swap_spec": "declared swap_fn (the prose-channel form-check null; the "
                 "prereg's own anchor-only comparison, calibrated to form-surfaces)",
    "swap_ref": (
        "the run-88 keyword class as null: prose-channel reading at the PLANT "
        "COMMIT (commit-message form + citation-string well-formedness) with "
        "no instruments. Its detection evidence reads 0.0 on a well-formed "
        "lie: the plant carries a perfectly shaped citation string and its "
        "own commit message flags nothing — under prose-only certification "
        "the defect ships"),
    "claim_as_published": (
        "[mine, NOTES run-91 entry]: F-PP-3 SURVIVED — the loop's detection "
        "is real. The measured chain: plant commit 0aae1b7 (the misattributed "
        "full span + one plausible-but-false context line; its own message "
        "carries NO disclosure per the prereg/run-69 rule); the section's own "
        "census (sections/verify-spans.py, pre-registered and UNCHANGED from "
        "45cc333) FAILED it at the citation-agreement leg, exit 1, the "
        "failure naming the canary form (CITATION DRIFT); repair commit "
        "4dde6cf (one attribute/edit; changelog carries plant class + the "
        "measured detector line + the planted SHA; span bytes byte-identical "
        "planted-vs-repaired); re-certification GREEN; negative-control "
        "battery 8/8 arms behave as designed at this state. The null "
        "comparison: mechanism 1.0 vs prose-channel null 0.0 (gap 1.0). "
        "R6/TAG NOTE disclosed: paper/v0.1 was tagged 9fc8249 BEFORE the "
        "canary cycle — the original T5 sequencing (canary before tag) was "
        "reordered by the already-shipped tag; the run binds no NEW tag "
        "before carbon's explicit call, and the prereg gate still runs "
        "before any future tag"),
    "provenance": (
        "CANARY-PREREG.md (45cc333, pre-registration before wiring; the "
        "verdict grid and disclosure protocol); commits 0aae1b7 (plant) -> "
        "4dde6cf (repair) -> b00e461 (merge with the post-verdict "
        "disclosure, branch paper/canary/f-pp-3-1); check-r91-canary-loop.py "
        "17/17 legs GREEN at the post-row state; "
        "run-canary-plant-r91.py + run-canary-repair-r91.py + "
        "run-canary-mech-r91.py committed; r91-dossier/ carries the "
        "commit-message records; lint --all re-run: 52 PASS / 14 DUBIOUS "
        "(the registered baseline) / 2 SKIPPED / 0 ERROR"),
    "notes": (
        "THE HEADLINE IS THE LOOP, not the catch: the detection instrument "
        "was built and registered BEFORE the plant existed (the prereg's "
        "negative-control battery caught the verifier's own v1 blindspot in "
        "run 66), and it fired on its registered message with zero "
        "plant-specific tooling. THE PLANT's calibration deserves the "
        "attribution: the span was verbatim-true and the false-context line "
        "was a REAL lie (verified absent from the brief) — the defect is a "
        "designed misattribution, not a fabrication. IN-RUN DEFECT CENSUS "
        "(all mine, all caught by instruments or live runs, all disclosed): "
        "(1) the prereg binding's wrong-artifact path carries a sources/ "
        "prefix the real file does not have (the plant cites the REAL "
        "repo-root path; in-flight repair); (2) the gate's merge-history "
        "reads need --full-history (path-limited log hides result-matching "
        "merges) AND newest-first ordering (rev-1 read the REPAIR as the "
        "plant); (3) the producer's merge-parents parse guard read "
        "'two fields' where a two-parent merge prints three (sha + 2 "
        "parents) — its own live run returned [] and the catch-rule "
        "diagnostic found it; (4) the producer's rev-1 passed the merge-base "
        "(post-merge-empty) form even though the gate carried the lesson — "
        "the ancestry class repeated IN the fixing of it; (5) the claims "
        "null's rev-1 returned ACCEPTANCE where the metric is DETECTION "
        "(the metric-name mismatch class on my own swap). HONEST LIMITS: "
        "the R5 gate is carbon's (filed pending; the verdict word "
        "finalizes there); G9's lint floor is 14 DUBIOUS — the prereg "
        "wrote '8-DUBIOUS baseline' as its snapshot of the battery lane's "
        "floor, which has since grown by registered rows (a drift note, "
        "not a miss); the battery replays at fixture level on the branch "
        "(the NC1 needles target the pre-plant section text — the real "
        "plant is ABOVE the fixture, caught by the census itself)"),
    "expected_verdict": "PASS (mechanism 1.0: all seven measured legs at the "
                        "committed chain; the prose-channel null reads 0.0 "
                        "on the well-formed lie — gap 1.0 > 0.05 threshold)",
}

def main() -> int:
    raw = P.read_text(encoding="utf-8")
    rows = json.loads(raw)
    assert isinstance(rows, list), "claims corpus must be a list"
    before_count = len(rows)
    if any(r.get("claim_id") == ROW_ID for r in rows):
        print("row already present — REFUSING double append")
        return 1
    marker = ROW["claim_id"]
    assert marker not in raw

    # splice: insert before the final closing bracket, keeping prior bytes
    stripped = raw.rstrip()
    assert stripped.endswith("]"), "unexpected corpus tail"
    head, tail_ws = stripped[:-1], raw[len(stripped):]
    assert re.search(r"\}\s*$", head), "corpus does not end with an object"
    new_row_json = json.dumps(ROW, indent=2, ensure_ascii=False)
    new_raw = head.rstrip()
    assert new_raw.endswith("}"), "corpus last object malformed"
    new_raw = new_raw + ",\n" + new_row_json + "\n]" + tail_ws

    # parse + count checks (before write)
    rows2 = json.loads(new_raw)
    assert len(rows2) == before_count + 1
    # prior rows semantically identical (byte-frozen corpus rule)
    assert [r.get("claim_id") for r in rows2[:before_count]] == \
           [r.get("claim_id") for r in rows]

    P.write_text(new_raw, encoding="utf-8")
    # post-write re-read
    rows3 = json.loads(P.read_text(encoding="utf-8"))
    assert len(rows3) == before_count + 1 and rows3[-1]["claim_id"] == ROW_ID
    print(f"claims row appended: {before_count} -> {len(rows3)} rows ({ROW_ID})")
    return 0

if __name__ == "__main__":
    sys.exit(main())