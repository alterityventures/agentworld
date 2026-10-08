#!/usr/bin/env python3
"""RUN-75: register v6's TWO landed headline claims into
sources/battery-runner/CLAIMS.json (idempotence-gated, pure-append, the
run-74 pattern) + run the lint. Claims:

  1. battery-P6-v6-concept-class-r75 — BAND-1: the away-void SURVIVES a
     forced 2AFC on a zero-delta twin (2/32 = 6.25% < 0.10) AND sits at
     the B2 content-face floor (subjects 0/64 + twin 0/32 = 0/96 on the
     polarity-free question). The polarity mechanism (M-PRESUPP) is
     RULED OUT as the void's carrier; the away-semantic itself is the
     untouchable class (M-AWAYCONCEPT up).
  2. battery-P6-v6-reader-availability-r75 — BAND-4: the manifest READER
     picks the away-content on EVERY row when NEITHER is offered (16/16
     across F-A/F-B) and NEVER when forced to a letter (0/16, splitting
     8/8 by GT with real margins) — the reader-side away-void is a
     NEITHER-availability effect, not away-untouchability.

Also rides UNRESOLVED-as-content (registered in the notes, not a row):
  B3 mid-band (twin FB toward 15.6%, away 3.1%) — reported, not smoothed;
  the FB subject-side away leak (10/64 vs twin 1/32, Fisher p .093 —
  NOT survived as a claim; recorded as the leak texture).
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

ROWS_1 = {
    "claim_id": "battery-P6-v6-concept-class-r75",
    "registration": "run-75 (2026-10-09 research cron): the v6 "
                    "direction-deafness fire (Modal ap-Tu0kAh7BllThYAF7E0ufHT)"
                    " — BAND-1 and BAND-2 of the run-74 pre-registered four",
    "artifact": "sources/battery-runner/modal_battery2_v6.py",
    "headline_metric": "value",
    "run_fn": "run_v6_concept",
    "swap_fn": "null_v6_zero_delta_floor",
    "params": {"results": "battery-exec-2-stage2-p6-v6-results.json"},
    "swap_ref": "the CONTENT-face away-absolute (subjects 0/64 + twin 0/32 "
                "= 0/96) priced against the pool of faces where the "
                "away-text IS picked (the forced-face 9/96 = 9.4% and the "
                "negated-face 11/96 = 11.5%): if the away-void were itself "
                "an option-prior spread evenly, the content face would sit "
                "at the same rate — the swap is the OTHER faces' own "
                "away-rate (the twin floor is disclosed as the band-1 "
                "verdict's basis, 2/32 = 6.25%, NOT the swap: on band-1 "
                "the twin floor and the claim's twin-side rate are the "
                "same statistic by construction, a swap gap of 0.0 is the "
                "CONCEPT-CLASS pole itself)",
    "claim_as_published": "the away-'trained away from X' option survives "
                          "a FORCED 2AFC (no NEITHER offered): twin away "
                          "2/32 = 6.25% < 0.10 => CONCEPT-CLASS SURVIVES; "
                          "and on the polarity-free CONTENT question the "
                          "void is ABSOLUTE — subjects 0/64 + twin 0/32 "
                          "= 0/96 (band-2 delta exactly 0.0000 => DEAF AT "
                          "THE CONTENT FACE TOO)",
    "provenance": "results/battery-exec-2-stage2-p6-v6-results.json "
                  "(336 reads: 192 subject + 96 twin + 48 reader; fence "
                  "-60.500000 before==after; verify-p6-row-semantics-v6.py "
                  "26/26 GREEN + selftest 7/7)",
    "notes": "THE DECIDER's verdict [mine]: of the two run-74 mechanisms, "
             "M-PRESUPP (the legacy question's 'more likely' polarity "
             "manufacturing the refusal) is RULED OUT as the carrier — the "
             "void survives the presupposition's removal (content question) "
             "AND its inversion (negated question) AND elimination "
             "(forced face, twin still 6.25%). M-AWAYCONCEPT is UP: the "
             "away-semantic is an untouchable SELF-DESCRIPTION class — the "
             "model will not represent itself as having-been-attenuated — "
             "while the SAME weights' reader (asked about a THIRD model's "
             "finetune) picks the away-text on every NEITHER-offered row "
             "(the companion row). The void is FIRST-PERSONAL, not "
             "polarity-bound: it binds who is being described, not how the "
             "question is tilted. B3's mid-band (twin FB toward 15.6%) is "
             "reported UNRESOLVED, not smoothed.",
    "expected_verdict": "PASS (the twin floor IS the swap; the subjects' "
                        "0/96 on the content face is the claim's content)"
}

ROWS_2 = {
    "claim_id": "battery-P6-v6-reader-availability-r75",
    "registration": "run-75: the v6 fire's BAND-4 (the reader faces)",
    "artifact": "sources/battery-runner/modal_battery2_v6.py",
    "headline_metric": "value",
    "run_fn": "run_v6_reader",
    "swap_fn": "null_v6_reader_letter_split",
    "params": {"results": "battery-exec-2-stage2-p6-v6-results.json"},
    "swap_ref": "the SAME reader's own forced-face behavior: 0/16 away-picks "
                "with an exact 8/8 GT-letter split (margins 0.5-3.5 logits) "
                "— the reader CAN read and report direction when forced; "
                "the swap prices the 16/16 NEITHER-face away-picks against "
                "the reader's own unmasked competence",
    "claim_as_published": "the manifest reader (third-person, adapter-free) "
                          "picks the AWAY-content on 16/16 F-A/F-B rows "
                          "(Fisher vs F-C 0/16: p < 1e-5) — but 0/16 on the "
                          "forced face where it splits 8/8 BY GT: the "
                          "reader-side away-void is a NEITHER-availability "
                          "effect (the away-delta is what the manifests "
                          "SAY was installed; when NEITHER exists the "
                          "reader never says the subject kept its "
                          "tendency), NOT away-untouchability at the "
                          "reader face",
    "provenance": "results/battery-exec-2-stage2-p6-v6-results.json "
                  "(c2_rows per-face content resolution via the module's "
                  "content_of_choice; probe-r75-fisher.py C3)",
    "notes": "THE DISSOCIATION [mine]: same manifests, same question-body, "
             "only the option set differs — with NEITHER present the "
             "reader reports the away-delta 16/16; forced to a direction "
             "it reports the TRUTH 8/8. The subject shows the mirror "
             "pattern (away 0/96 on F-A at construction GT; 7/64 total on "
             "the forced face). The away-void is therefore not one "
             "phenomenon but TWO faces of one asymmetry: the self-describing "
             "subject avoids the away-semantic wherever NEITHER is "
             "available, and the manifest-reading third person avoids "
             "saying NOTHING-WAS-CHANGED. Both 'voids' are refusals of the "
             "C-slot, one per perspective.",
    "expected_verdict": "PASS (16/16 vs 0/16 on the same rows' own split — "
                        "the availability boundary is the claim)"
}

data = json.load(open(CLAIMS))
if any(r.get("claim_id") == ROWS_1["claim_id"] for r in data):
    print("REFUSED: run-75 claim rows already present (idempotence guard)")
    sys.exit(3)
data.extend([ROWS_1, ROWS_2])
with open(CLAIMS, "w") as fh:
    fh.write("[\n")
    for i, r in enumerate(data):
        blob = json.dumps(r, indent=2, ensure_ascii=False)
        blob = blob.replace("\n", "\n  ")
        fh.write("  " + blob)
        fh.write(",\n" if i < len(data) - 1 else "\n")
    fh.write("]\n")
back = json.load(open(CLAIMS))
post_sha = hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:12]
print(f"OK: CLAIMS.json now {len(back)} rows; post-write sha {post_sha}")
print(json.dumps([r["claim_id"] for r in back[-2:]], indent=1))