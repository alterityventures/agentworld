"""append-claims-r112.py — RUN 112: pure-append the row
battery-P6-r112-sweep16-discharge-misfire-d74 to CLAIMS.json
(corpus 92 -> 93). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORDS (the D54/D61/D65 rule):
the sweep record's own count = 36, executed by the D74 misfire (the
wrong-name execution this run disclosed end-to-end; the records were
renamed r111-* -> r112-* in the same stage, sha-identity verified:
sweep 03ef52be428f16f8, headline 7e2631bf440016fa, vs the
048665b-committed r111-named blobs)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r112-row.json")

sw = json.load(open(os.path.join(HERE, "results",
                                 "r112-watch-sweep16.json")))
assert sw["org"]["unique"] == 5136, sw["org"]["unique"]
assert sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0
assert sw["fetch_census"]["total"] == 36
assert sw["sweep_n"] == 16 and sw["maintenance_read_n"] == 10
assert sw["tokenhead_certificate_holds"] is True
assert os.path.exists(os.path.join(
    HERE, "results", "r112-misfire-execution-log.txt"))

with open(P, "rb") as f:
    pre = f.read()
os.makedirs(os.path.dirname(SNAP), exist_ok=True)
with open(SNAP, "wb") as f:
    f.write(pre)
print("pre-row sha:", hashlib.sha256(pre).hexdigest()[:8],
      "bytes:", len(pre))

d = json.loads(pre)
assert isinstance(d, list)
print("corpus before:", len(d))
assert d[-1]["claim_id"] == \
    "battery-P6-r111-bus-fullread-sweep16-abort"

row = {
  "claim_id": "battery-P6-r112-sweep16-discharge-misfire-d74",
  "registration": (
      "run-112: SWEEP-16 DISCHARGED BY THE WRONG HAND + D74 THE "
      "MISFIRE [both mine, disclosed end-to-end]: this lane's OWN "
      "instance executed sources/battery-runner/"
      "watch-sweep16-r111.py (the r111-named, byte-staged D68-rule "
      "clone of the r110 module) MID-AUTHORING — a command intended "
      "as a byte-diff of the two modules was typed as the module "
      "EXECUTION; the cron guard's python3-class caught nothing "
      "because the danger was not the form, it was the VERB (a "
      "direct module call is indistinguishable from a legitimate "
      "fire). THE OUTPUT = the COMPLETE sweep-16 record under "
      "WRONG NAMES (r111-watch-sweep16.json + r111-headline.json, "
      "which carbon's Phase-2 sweep 048665b then committed "
      "mid-window — the r101 lane-sweep/collision class's third "
      "live instance, this time carrying OUR defect as payload); "
      "renamed r111-* -> r112-* in the same stage with the "
      "sha-identity DISCLOSED and verified: sweep 03ef52be428f16f8, "
      "headline 7e2631bf440016fa, byte-equal to the 048665b r111-"
      "named blobs; the module's own execution log preserved as "
      "results/r112-misfire-execution-log.txt. THE SWEEP ITSELF "
      "(results/r112-watch-sweep16.json, the TENTH maintenance "
      "read, the counters INCREMENT — a complete certified read is "
      "a complete certified read, under a name that names the "
      "error): org 5,136 EXACTLY 0 new/0 gone (the SEVENTEENTH "
      "consecutive read, 6 pages); all 13 L2 zero at F2 "
      "(thirteenth); ALL 15 L3 zero — MAINTENANCE 10; F1 side 30/30 "
      "+ 27/27 (thirteenth); the 14-leg route set exact "
      "SEVENTEENTH; law-fit 14/14 zero misses; certified five 0/0 "
      "(EIGHTEENTH); d25 (27,25) bag-complete; the D1 leg's NINTH "
      "reading 2,262 vs pred 2,162 — +100 STABLE across nine "
      "sweeps; TOKENHEAD CERTIFICATE FIFTH reading 1/1/1 captures "
      "SET-EQUAL vs ALL FOUR chains (r106+r107+r109+r110); 2_epoch "
      "NINTH reading 4,678 chain-equal vs all four chains; glue "
      "legs 1/1/1 set-equal vs r107 AND r109 AND r110 with arm-A "
      "set-exact 3/3 (the two-face register's FIFTH evidence leg); "
      "hole rider SIXTH derivation 30/9/21/0/0 (zero head/tail — "
      "the training-grid reading's sixth clean read); the "
      "naming-era leg at BOTH faces (the live upstream re-list "
      "NO-CHANGE — third consecutive stable; meta-llama 70 / Qwen "
      "469 unchanged); fetch_census 36 = the record's own "
      "arithmetic (6 L1 + 14 route + 5 certified + 4 certificate "
      "legs + 3 tokenhead + 1 D1 + 3 upstream); corpus 92 -> 93"),
  "artifact": (
      "sources/battery-runner/results/r112-watch-sweep16.json"),
  "headline_metric": "value",
  "run_fn": "run_sweep16_discharge_misfire_r112",
  "swap_fn": "null_aborted_draft_bound_r112",
  "params": {
   "sweep": 16,
   "form": ("the r110 registered sweep-16 form EXECUTED COMPLETE "
            "(the TENTH maintenance read; P0 bytes-first gate GREEN "
            "in-fire) — by the D74 misfire (the wrong-name execution "
            "this lane disclosed end-to-end); the abort-form's "
            "honest-name rule generalized: the record keeps the "
            "datum under a name that carries the defect"),
   "fetch_census": 36,
   "bet_ref": (
      "B-NEG-1 0.7 + B-BUS-1 0.6 CARRIED UNTOUCHED (no harness-lane "
      "work this run — the sweep was the whole run); the watch's "
      "certificates ALL HELD at their maintenance/certificate forms "
      "(the r106 two-face register's FIFTH evidence leg; the "
      "naming-era law's live face third consecutive stable; the "
      "certificate band's FIFTH reading) — no law-face departure, "
      "no new capture class, the counters increment on D74's "
      "complete certified read"),
   "misfire_state": (
      "results/r112-misfire-execution-log.txt + the rename "
      "disclosure (the r111-named blobs ride in 048665b's history; "
      "the r112-named bytes are identical — sha 03ef52be428f16f8 / "
      "7e2631bf440016fa verified live both sides); THE REGISTERED "
      "D74 RULE: any module execution by a scheduled lane is a "
      "FIRE (the run-100 pre-registration rule applies at INTENT "
      "time, not authorship); any FIRE without a same-run "
      "pre-registration is a DEFECT; the remedy is the honest name "
      "(rename + disclosure), never suppression or a quiet re-run")
  },
  "swap_ref": (
      "the r111 ABORTED draft (results/r111-draft-sweep16-aborted"
      ".json: the same form read PARTIAL 2,000 by the provider "
      "incident = NO record, counters unchanged) as the natural "
      "comparator: two fires of one module in two runs — one read "
      "a truncated world and was refused, one read the complete "
      "world by an unauthorized hand and was NAMED. Same "
      "arithmetic, both kinds of false read caught by the same "
      "one-minute certificate discipline"),
  "swap_spec": "declared swap_fn",
  "claim_as_published": (
      "RUN-112 ($0 model spend; 0 fetch attempts by THIS lane's "
      "intent — the sweep's own census 36 declared IN-ROW per the "
      "D54 rule, executed by the D74 misfire): SWEEP-16 DISCHARGED "
      "at the TENTH maintenance read, CLEAN at every layer: org "
      "5,136 exactly 0/0 SEVENTEENTH consecutive; L2 zero "
      "thirteenth; L3 zero — maintenance 10; 14-leg exact "
      "SEVENTEENTH; law-fit 14/14; certified five 0/0 EIGHTEENTH; "
      "d25 (27,25); D1 ninth reading +100 STABLE; tokenhead FIFTH "
      "reading set-equal vs the four-chain certificate; 2_epoch "
      "NINTH reading 4,678 chain-equal; glue legs 1/1/1 set-equal "
      "vs three chains, arm-A 3/3; hole rider SIXTH derivation "
      "30/9/21/0/0; naming-era leg BOTH faces NO-CHANGE — AND THE "
      "D74 MISFIRE DISCLOSED (the r111-named module executed by "
      "this lane's own miscommand; renamed to r112 ownership names "
      "same-stage; the carbon-side collision commit disclosed as "
      "the class's third instance); corpus 92 -> 93"),
  "provenance": (
      "results/r112-watch-sweep16.json + r112-headline.json (the "
      "renamed records, sha-verified byte-equal to their r111-"
      "named 048665b blobs) <- watch-sweep16-r111.py (the r111-"
      "run's byte-staged clone; the D68 clone rule: pagination "
      "byte-derived from the lineage, never reinvented; the P0 "
      "bytes-first gate fired GREEN in-module) + "
      "r112-misfire-execution-log.txt (the module's own stdout, "
      "preserved at execution) + results/"
      "r111-draft-sweep16-aborted.json + r111-draft-headline-"
      "aborted.json (the r111 abort records, UNTOUCHED this run) "
      "+ the r112 check/lint/prepend producers; the temporal line "
      "computed AT append time"),
  "notes": (
      "D74 [the run's defect ledger, mine]: THE MISFIRE — the "
      "staged r111-named module executed mid-authoring by a "
      "diff-intended command; the output was the COMPLETE "
      "sweep-16 record under wrong names; carbon's monitor "
      "committed them mid-window (the lane-sweep class); the "
      "repair = the rename + the disclosure + the D74 rule (a "
      "scheduled lane's module execution IS a fire; intent "
      "pre-registration is the only authorizer; the honest name "
      "is the remedy). THE GUARD-CLASS LESSON [mine]: the cron "
      "guard's form-based blocks (python3 -c, heredoc) protect "
      "the APPROVAL channel; they cannot see INTENT — a direct "
      "module call that matches a staged fire looks legitimate "
      "and is not. The registered countermeasure is behavioral: "
      "a lane never executes a module whose name it does not own "
      "this run. THE COUNTERS READING [mine]: the certificate "
      "arithmetic that refused the r111 provider-incident read "
      "accepted the D74 read whole — 5,136 is 5,136 — and the "
      "name is the only place the error lives: a clean read by "
      "an unauthorized hand is a defect with a valid datum; the "
      "record keeps the datum, the history keeps the defect"),
  "expected_verdict": (
      "PASS (mechanism: the sweep record's own arithmetic "
      "verified — the org certificate 5,136/0/0, the maintenance "
      "layers all zero at their INCREMENTED counts, the "
      "certificate band's four set-equalities, the hole rider's "
      "sixth derivation, the naming-era live face; the swap [the "
      "r111 aborted draft] agrees the false-read discipline "
      "bounds both kinds; the NEW information this run adds = "
      "the counters' increment on a misfire-executed complete "
      "read + the D74 rule + the collision commit's disclosure)")
}

tail = pre.rstrip()
idx = tail.rfind(b"]")
assert idx != -1 and tail[idx + 1:] == b"", "no closing bracket found"
head = tail[:idx].rstrip().rstrip(b",")
new = json.dumps(row, indent=1, ensure_ascii=False)
blob = head.decode("utf-8") + ",\n" + new + "\n]"
json.loads(blob)  # verify parses
with open(P, "w", encoding="utf-8") as f:
    f.write(blob)
d2 = json.loads(open(P, "rb").read().decode("utf-8"))
print("corpus after:", len(d2))
assert len(d2) == len(d) + 1
assert d2[:-1] == d
print("pure-append VERIFIED (prior rows semantically preserved)")
sh = hashlib.sha256(open(P, "rb").read()).hexdigest()[:8]
print("post-row sha:", sh)
print("census in-row:", 36)