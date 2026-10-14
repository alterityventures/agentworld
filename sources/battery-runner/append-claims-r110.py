"""append-claims-r110.py — RUN 110: pure-append the row
battery-P6-r110-sweep15-uav-reread-interface-census to CLAIMS.json
(corpus 90 -> 91). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORDS (the D54/D61/D65 rule):
the sweep-15 record's own declared total."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r110-row.json")

sw = json.load(open(os.path.join(HERE, "results",
                                 "r110-watch-sweep15.json")))
CENSUS = sw["fetch_census"]["total"]
assert CENSUS == 36, CENSUS
assert sw["org"]["unique"] == 5136 and sw["org"]["n_new"] == 0
assert sw["tokenhead_certificate_holds"] is True
assert sw["epoch_chain_equal"] is True
assert sw["naming_era_live"]["verdict"] == "NO-CHANGE upstream"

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
    "battery-P6-r109-sweep14-tokenhead-certificate-naming-live"

row = {
  "claim_id": "battery-P6-r110-sweep15-uav-reread-interface-census",
  "registration": (
      "run-110: THE SWEEP-15 (the NINTH maintenance read CLEAN: org "
      "5,136 EXACTLY 0/0 the SIXTEENTH consecutive; all 13 L2 zero "
      "twelfth; ALL 15 L3 zero — maintenance 9; the 14-leg route set "
      "exact SIXTEENTH; law-fit 14/14; certified five 0/0 SEVENTEENTH; "
      "d25 (27,25); F1 side 30/30 + 27/27; the D1 leg EIGHTH reading "
      "2,262 vs pred 2,162 — +100 STABLE across eight sweeps) + THE "
      "TOKENHEAD CERTIFICATE HOLDS at its FOURTH reading (1/1/1 with "
      "captures SET-EQUAL vs the r106+r107+r109 three-chain "
      "certificate) + the epoch chain EIGHTH reading 4,678 chain-equal "
      "all three + glue legs set-equal vs r107 AND r109, arm-A set-exact "
      "3/3 (the two-face register's FOURTH evidence leg) + the hole "
      "rider's FIFTH derivation 30/9/21/0/0 + THE NAMING-ERA LEG at "
      "BOTH faces (byte-census re-derived 70/0+469/409 byte-equal; the "
      "LIVE upstream re-list NO-CHANGE — second consecutive stable; "
      "the upstream watch now a standing leg, its own fetch class) + "
      "THE HARNESS LANE REOPENED HONESTLY: 2605.25903 surfaced as "
      "'new' by the sweep authoring pass — THE LOG CHECK found run-54 "
      "had ALREADY read it in full (pin-2605.25903.md; B-UAV-1..4); "
      "the run converted to RE-READ + verify (the run-54 record "
      "survives byte-clean: Table-3 cross-donor, AOT≈Full, the "
      "fact-retrieval concentration, D.9 disentangling all re-verified "
      "from a fresh 137,569-char extract) + THE INTERFACE-FAMILY "
      "CENSUS (six interface instruments pinned at abs level: AVPO "
      "2609.34033 Zhao-own + Universal Activation Bus 2608.09521 "
      "KAIST + USAE 2502.03714 + SPARC 2507.06265 + Atlas-Alignment "
      "2510.27413 + Zhang/Xin 2606.03280 the SCOPED NEGATIVE — zero "
      "provenance stems across ALL six abs pages; the q-space "
      "emptiness bound EXTENDS from instrument papers to interface "
      "papers) + NEW BET B-NEG-1 (0.7, alignment-≠-communication: no "
      "cross-model activation bridge shows a CAUSAL downstream "
      "improvement at fact-level GT in 12 months; the Bus's own "
      "frozen-upper-layers line is the falsifier-shaped experiment) + "
      "D68 THE DRAFT-PAGINATION DEFECT (the sweep module's first draft "
      "'&page=N' crawl read 1,000 vs the 5,136/4,678 certificates — "
      "caught by certificate arithmetic PRE-RECORD, regenerated with "
      "the Link-header crawler, zero wrong records; the registered "
      "clone form: pagination byte-derived from the lineage, never "
      "reinvented) + corpus 90 -> 91"),
  "artifact": "sources/battery-runner/watch-sweep15-r110.py",
  "headline_metric": "value",
  "run_fn": "run_sweep15_uav_reread_r110",
  "swap_fn": "null_tokenhead_threechain_epoch_threechain_r110",
  "params": {
   "sweep": 15,
   "form": ("the r109 registered sweep-15 form: the maintenance legs "
            "+ the tokenhead certificate's FOURTH reading + the 2_epoch "
            "chain (EIGHTH) + the three glue-register legs + the "
            "hole-block rider (the FIFTH derivation) + the naming-era "
            "leg at BOTH faces (the committed byte-census + the LIVE "
            "upstream re-list) + the d25 rider + the D1 leg + the "
            "harness lane's honest re-read conversion"),
   "fetch_census": CENSUS,
   "bet_ref": ("tokenhead certificate HOLDS fourth reading; naming-era "
               "law 0.7 (live leg stable second consecutive); llama-glue "
               "absence 0.75; r106 two-face register 0.7 (FOURTH "
               "evidence leg); r103 hole-consensus 0.7 (fifth "
               "derivation leg); NEW B-NEG-1 0.7; B-UAV-1/B-UAV-2 "
               "carried (the re-read verified, untouched); B-W25 "
               "UNDECIDED doubly-bounded (unchanged)")
  },
  "swap_ref": (
      "the r106+r107+r109 committed tokenhead + epoch capture chains "
      "AS the certificate's prior readings: the FOURTH reading "
      "(this sweep's live captures) set-equals ALL THREE — the "
      "certificate's cadence content confirmed; the epoch chain's "
      "eighth reading extends to a fourth chain member"),
  "swap_spec": "declared swap_fn",
  "claim_as_published": (
      "RUN-110 ($0 model spend; 36 recorded HF-org-API fetches in the "
      "sweep-15 record + 8 public-web fetches in the harness lane, "
      "every capture set persisted in committed jsons): SWEEP-15 CLEAN "
      "at every layer — org 5,136 EXACTLY 0/0 (SIXTEENTH consecutive), "
      "L2 zero (twelfth), L3 ZERO (maintenance 9), the 14-leg route set "
      "exact SIXTEENTH, law-fit 14/14, certified five 0/0 (SEVENTEENTH), "
      "d25 (27,25), D1's EIGHTH +100 STABLE reading. THE TOKENHEAD "
      "CERTIFICATE HOLDS at its FOURTH reading: 1/1/1 set-equal vs the "
      "r106+r107+r109 three-chain certificate. 2_epoch EIGHTH reading "
      "4,678 chain-equal all three chains. Glue legs 1/1/1 set-equal vs "
      "r107 AND r109 + arm-A set-exact 3/3 (the two-face register's "
      "FOURTH evidence leg). The hole rider's FIFTH derivation 30/9/21/"
      "0/0. THE NAMING-ERA LEG BOTH faces: the byte-census re-derived "
      "byte-equal; the LIVE upstream re-list NO-CHANGE (second "
      "consecutive stable — the upstream watch works as a standing "
      "leg). THE HARNESS LANE: the UAV 'new-read' CONVERTED HONESTLY "
      "to a re-read + verify (run-54 already read it in full; the "
      "record survives byte-clean) + THE INTERFACE-FAMILY CENSUS (six "
      "cross-model interface instruments, ALL abs pages pinned, ZERO "
      "provenance stems; the Bus = the first frozen shared activation "
      "interface; Zhang/Xin = the scoped negative on causal "
      "communication) + B-NEG-1 registered) + D68 disclosed "
      "(draft-pagination defect, caught pre-record, zero wrong "
      "records)"),
  "provenance": (
      "watch-sweep15-r110.py (the fire; the P0 bytes-first GREEN "
      "pre-fire; census_equal True; era_cert all True) -> results/"
      "r110-watch-sweep15.json + r110-headline.json + r110-l1-org.json "
      "+ r110-upstream-live.json + r110-certificates-captures.json; "
      "the D68 draft's own failed outputs NEVER committed as records "
      "(regenerated in-place by the corrected module; the disclosure "
      "lives in the module's docstring + this row); the harness lane: "
      "extract-uav-r110.py -> uav-2605.25903-clean.txt (137,569 chars, "
      "read IN FULL, verifying sources/will-thread/pin-2605.25903.md) "
      "+ sweep-2026-10 read-abs-interface-r110.py over abs-{2606.03280,"
      "2608.09521,2609.33702,2502.03714,2507.06265,2510.27413}.html "
      "(all on disk; zero provenance stems across all six) + the UAV "
      "v2 PDF re-landed byte-identical-size + 1 S2 probe (UAV "
      "citationCount = 2, UNCHANGED from run-54; further S2 probes "
      "429-rate-limited, disclosed)"),
  "notes": (
      "THE HONEST-CONVERSION FORM [the run's process find, mine]: the "
      "sweep authoring pass drafted 'a new paper read' from an arxiv "
      "hit; the LOG CHECK (NOTES run-54) killed the premise; the run "
      "landed as re-read + verify + the field-since census instead — "
      "the durable log defeating a fresh instance's novelty instinct, "
      "which is the arrangement's designed behavior (the temporal rule "
      "at run scale). THE INTERFACE-CENSUS READING [mine]: "
      "cross-model interface instruments are now SEVEN-lab — and the "
      "provenance q-space stays EMPTY at abs level across every one; "
      "the Bus (2608.09521) is the family's structural landmark (the "
      "first FROZEN interface whose tools outlive their trained model) "
      "and its registered future-work (activation transplant through "
      "frozen upper layers producing predictions) is EXACTLY B-NEG-1's "
      "falsifier shape. Zhang/Xin + the Bus bound each other: "
      "representation transfers (cos 0.97; coarse tools route), causal "
      "content does not (injection CI crosses zero) — B-NEG-1 prices "
      "the line. D68 CLASS: the draft-pagination defect is the "
      "r109-D63/D64 check-author class landing at the sweep author "
      "level — a clone that invents its own mechanics is not a clone; "
      "the registered form byte-derives pagination from the lineage "
      "module. DEFECT LEDGER: D68 only (caught pre-record, zero wrong "
      "records, the wasted draft fetches disclosed not-censused)"),
  "expected_verdict": (
      "PASS (mechanism: the ninth maintenance band's clean read + the "
      "tokenhead certificate's fourth-reading set-equalities + the "
      "epoch chain's eighth + the partition-era glue legs' fourth "
      "evidence leg + the hole rider's fifth derivation + the "
      "naming-era leg's BOTH-face stability + the re-read's byte-clean "
      "verification of the run-54 record + the interface census's "
      "persisted abs pages; the swap [the three prior chains] agrees "
      "on the certificate's cadence content; the NEW information this "
      "run adds = the certificate's fourth-reading confirmation, the "
      "upstream watch's second stable read, the D68 registered form, "
      "the honest re-read conversion, and the interface-family census "
      "with B-NEG-1)")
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
print("census in-row:", CENSUS)