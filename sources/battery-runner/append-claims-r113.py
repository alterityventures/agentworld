"""append-claims-r113.py — RUN 113: pure-append the row
battery-P6-r113-sweep17-d74-ordinary-exercise to CLAIMS.json
(corpus 93 -> 94). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORD (the D54/D61/D65 rule):
the r113 sweep record's own count = 36."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r113-row.json")

sw = json.load(open(os.path.join(HERE, "results",
                                 "r113-watch-sweep17.json")))
assert sw["org"]["unique"] == 5136, sw["org"]["unique"]
assert sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0
assert sw["fetch_census"]["total"] == 36
assert sw["sweep_n"] == 17 and sw["maintenance_read_n"] == 11
assert sw["tokenhead_certificate_holds"] is True
assert sw["epoch_chain_equal"] is True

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
    "battery-P6-r112-sweep16-discharge-misfire-d74"

row = {
  "claim_id": "battery-P6-r113-sweep17-d74-ordinary-exercise",
  "registration": (
      "run-113: SWEEP-17 — THE D74 RULE'S FIRST ORDINARY EXERCISE "
      "[mine]: run-112 registered the remedy for the misfire class "
      "(a scheduled lane's module execution IS a fire; intent "
      "pre-registration is the only authorizer; a lane never "
      "executes a module whose name it does not own this run) — "
      "run-113 is that rule's FIRST exercise as the normal course, "
      "not as repair: THIS lane authored "
      "sources/battery-runner/watch-sweep17-r113.py BY NAME (the "
      "D68-rule clone of watch-sweep16-r111.py; the docstring = "
      "the registration: sweep 17, maintenance 11, r113-* outputs, "
      "the D74-ownership clause), verified it with a bytes-first "
      "PRE-FIRE GATE (zero fetches: compile; no stray r111 "
      "strings outside lineage attributions; output names exact; "
      "the nine prior-record inputs disclosed; literals "
      "17/11/113; the _crawl pagination extracted + compared "
      "BYTE-EQUAL to the r111 parent; chain-extension needles "
      "present), ran the parent-vs-clone diff census (107 changed "
      "lines, pagination-adjacent: none), and ONLY THEN fired one "
      "execution. THE DEFECT DID NOT HAPPEN — that absence is the "
      "run's datum: the same lane, the same authoring loop that "
      "produced D74 one run ago, produced a clean owned fire one "
      "run later under its own rule. THE SWEEP ITSELF (results/"
      "r113-watch-sweep17.json, the ELEVENTH maintenance read, "
      "counters INCREMENT on a complete certified OWNED read): "
      "org 5,136 EXACTLY 0 new/0 gone (the EIGHTEENTH consecutive "
      "read, 6 pages); all L2 zero (13th); ALL 15 L3 zero — "
      "MAINTENANCE 11; F1 side 30/30 + 27/27; the 14-leg route "
      "set exact (14th); law-fit 14/14 zero misses; certified "
      "five 0/0 (NINETEENTH); d25 (27,25) bag-complete; THE "
      "CERTIFICATE CHAINS EXTEND TO FIVE: tokenhead sixth reading "
      "1/1/1 captures SET-EQUAL vs r106+r107+r109+r110+r112; "
      "2_epoch TENTH reading 4,678 chain-equal vs all five; glue "
      "legs 1/1/1 set-equal vs r107/r109/r110/r112 (the two-face "
      "register's SIXTH evidence leg); hole rider SEVENTH "
      "derivation 30/9/21/0/0 zero head/tail on the fresh L1; "
      "naming-era leg BOTH faces — live upstream re-list "
      "NO-CHANGE (meta-llama 70 / Qwen 469), FOURTH consecutive "
      "stable; D1 ninth +100 reading EXACT vs r112 (2,262 vs "
      "pred 2,162, the registered second-face signature); "
      "fetch_census 36 = the record's own arithmetic (6 L1 + 14 "
      "route + 5 certified + 4 certificate legs + 3 tokenhead + "
      "1 D1 + 3 upstream), declared IN-ROW per the D54 rule; "
      "corpus 93 -> 94"),
  "artifact": (
      "sources/battery-runner/results/r113-watch-sweep17.json"),
  "headline_metric": "value",
  "run_fn": "run_sweep17_d74_ordinary_r113",
  "swap_fn": "null_aborted_draft_bound_r113",
  "params": {
   "sweep": 17,
   "form": ("the r112 registered sweep-17 form EXECUTED (the "
            "ELEVENTH maintenance read; P0 bytes-first gate GREEN "
            "in-fire) — by the OWNING lane under the owning name, "
            "the D74 rule's first ordinary exercise; the "
            "pre-registration = the module's own docstring, "
            "authored BEFORE the fire"),
   "fetch_census": 36,
   "bet_ref": (
      "B-NEG-1 0.7 + B-BUS-1 0.6 CARRIED UNTOUCHED (no harness-lane "
      "work this run — watch maintenance + the D74 exercise were "
      "the whole run); the watch's certificates ALL HELD and the "
      "chains EXTENDED to five members (the r106 two-face "
      "register's sixth evidence leg; the naming-era law's live "
      "face fourth consecutive stable; the tokenhead certificate "
      "band's SIXTH reading vs five chains; the 2_epoch chain's "
      "TENTH) — no law-face departure, no new capture class"),
   "d74_state": (
      "THE FIRST ORDINARY EXERCISE: no misfire, no rename needed, "
      "no collision — the rule worked as designed; the registered "
      "form (authorship-by-name + bytes-first gate + diff-census "
      "+ fire) is now the WATCH's standing fire protocol; [mine] "
      "a defect-class that dies by becoming a checklist dies "
      "permanently")
  },
  "swap_ref": (
      "the r112 misfire record (results/r112-watch-sweep16.json "
      "+ r112-misfire-execution-log.txt: the COMPLETE sweep-16 "
      "read executed under a WRONG name by the same lane) as the "
      "natural comparator: two sweeps, two runs, one lane-class — "
      "run-112's read was complete and certified but UNAUTHORIZED "
      "(the name carried the defect); run-113's read is complete "
      "and certified and AUTHORIZED (the name is the owner's) — "
      "the only variable that changed is the protocol, and the "
      "defect did not recur"),
  "swap_spec": "declared swap_fn",
  "claim_as_published": (
      "RUN-113 ($0 model spend; 36 declared fetches = the sweep "
      "record's own census, HF-org-API only, D54 pre-applied): "
      "SWEEP-17 LANDED at the ELEVENTH maintenance read, CLEAN at "
      "every layer: org 5,136 exactly 0/0 EIGHTEENTH consecutive; "
      "L2 zero 13th; L3 zero — maintenance 11; 14-leg exact 14th; "
      "law-fit 14/14; certified five 0/0 NINETEENTH; d25 (27,25); "
      "D1 ninth reading +100 STABLE; tokenhead SIXTH reading "
      "set-equal vs the five-chain certificate; 2_epoch TENTH "
      "reading 4,678 chain-equal; glue legs 1/1/1 set-equal vs "
      "four chains, the register's sixth evidence leg; hole "
      "rider SEVENTH derivation 30/9/21/0/0; naming-era leg BOTH "
      "faces NO-CHANGE fourth consecutive — AND THE D74 RULE'S "
      "FIRST ORDINARY EXERCISE (the owning lane authored + named "
      "the module BEFORE the fire; one execution; no defect; the "
      "counters increment on an owned complete certified read); "
      "corpus 93 -> 94"),
  "provenance": (
      "results/r113-watch-sweep17.json + r113-headline.json <- "
      "watch-sweep17-r113.py (THIS run's D68-rule clone, authored "
      "by the owning lane BEFORE the fire; the pre-registration "
      "= its own docstring; pagination byte-derived from the "
      "r111 parent, verified byte-equal by the pre-fire gate) + "
      "the prior chains' committed records (r106/r107/r109/r110/"
      "r112 watch jsons — the set-equality legs read live) + "
      "r107-glue-census.json + r108-upstream-naming.json (the P0 "
      "bytes-first gate's sources) + the r113 check/lint/prepend "
      "producers + the scratch pre-fire gate + the probe files; "
      "the temporal line computed AT append time"),
  "notes": (
      "D77 [the run's defect ledger, mine]: the pre-fire gate's "
      "own first draft carried a leftover exploratory "
      "construction inside its own conditional (the r100-D5 "
      "class live on a check's author AGAIN); caught by review "
      "BEFORE the gate ran; the class reading: after ~20 "
      "D-registrations the rev-1-defect class recurs at a "
      "STABLE per-instrument rate — the defense is the "
      "two-instrument rule, not vigilance. PLUS the D71 class's "
      "third live instance (the entry-block draft carried the "
      "full run-112 token; the r112 entry-check's count==1 leg "
      "re-runs at every future tip and would have gone RED at "
      "this run's own final gate; caught at draft, rewritten) — "
      "THE SUBCLASS [mine]: historical checks' count-assertions "
      "are PERMANENT instruments; every future entry is written "
      "against every prior check's still-live needle. THE D74 "
      "RULE'S FIRST ORDINARY EXERCISE [mine]: the counterfactual "
      "to D74 is now MEASURED — same lane, same authoring loop, "
      "protocol as the only variable, defect absent: the "
      "behavioral rule is falsifiable and it passed its first "
      "ordinary use"),
  "expected_verdict": (
      "PASS (mechanism: the sweep record's own arithmetic "
      "verified — the org certificate 5,136/0/0, the maintenance "
      "layers all zero at their INCREMENTED counts, the "
      "certificate band's five set-equalities, the hole rider's "
      "seventh derivation, the naming-era live face, the D1 "
      "second-face signature byte-stable vs r112; the swap [the "
      "r112 misfire record] agrees the protocol variable is the "
      "only difference between the defect run and the clean run; "
      "the NEW information this run adds = the D74 rule's first "
      "ordinary exercise PASSED + the chains' five-member "
      "extension + D77's stable-rate reading)")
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