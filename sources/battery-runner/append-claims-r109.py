"""append-claims-r109.py — RUN 109: pure-append the row
battery-P6-r109-sweep14-tokenhead-certificate-naming-live to CLAIMS.json
(corpus 89 -> 90). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORDS (never drafted by hand —
the D54/D61/D65 rule): the r109 fetch count = 33 (the sweep record's
own census total) + 2 (the live upstream leg's own declared field)
= 35."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r109-row.json")

sw = json.load(open(os.path.join(HERE, "results",
                                 "r109-watch-sweep14.json")))
ul = json.load(open(os.path.join(HERE, "results",
                                 "r109-upstream-live.json")))
CENSUS = (sw["fetch_census"]["total"]
          + ul["fetch_census"]["upstream_live"])  # 33 + 2 = 35
assert CENSUS == 35, CENSUS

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
    "battery-P6-r108-naming-grammar-glue-mechanism"

row = {
  "claim_id": "battery-P6-r109-sweep14-tokenhead-certificate-naming-live",
  "registration": "run-109: THE WATCH'S SWEEP-14 (the EIGHTH maintenance read CLEAN: org 5,136 EXACTLY 0/0 the FIFTEENTH consecutive; all 13 L2 zero at F2 eleventh; ALL 15 L3 zero — maintenance 8; the 14-leg route set exact FIFTEENTH; law-fit 14/14; certified five 0/0 sixteenth; d25 (27,25); F1 side-read 30/30 + 27/27 eleventh; the D1 leg SEVENTH reading 2,262 vs pred 2,162 — +100 STABLE across seven sweeps) + THE TOKENHEAD CERTIFICATE BAND CLOSED (the registered third set-equality landed: unusedllama/unusedqwen/unusedllama3370b live 1/1/1 with full captures SET-EQUAL vs BOTH the r106 + r107 chains — the drift leg is now a CERTIFICATE with a cadence) + the 2_epoch SEVENTH reading 4,678 chain-equal vs BOTH chains + the glue-register legs 1/1/1 set-equal vs r107 + arm-A set-exact 3/3 (the two-face register's THIRD evidence leg) + THE NAMING-ERA LEG'S LIVE FACE (the upstream re-list probe [2 recorded fetches, ids-only]: NO-CHANGE upstream 0/0 both orgs basename-normalized, glue-heads 0/70 + 409/469 unchanged — the era law's live leg = an UPSTREAM WATCH now, its own fetch class; the P0 byte-census form rode as its committed complement) + THE ARM ARITHMETIC (409 = 404 + 5: the r108 404 = the ^qwen\\d-head count, +5 CodeQwen1.5 word-glue heads — both arms byte-derived, one census; no org renumber, the prior checks byte-frozen) + THE HYGIENE CELL'S SECOND LEG (the controlled concealment attempt FIRED + MEASURED: the temporal line's %%CELL-CONCEALED%% placeholder at the entry text; the value 58m persisted in THREE other surfaces ALL DISCLOSED BY THE ATTEMPT'S OWN DESIGN — the reading [mine]: concealment reachable here only as DISCLOSED concealment; a measured instance on the structural side of carbon's structural-vs-cultivated call, falsifiable at any future silent hold) + THE 21-LEG ARMFIT (arm A 11/21 SET-EXACT; the 10 misses = the SAME four committed classes; partition_covers_all=true, unexplained_misses=[] — zero new class) + D62-D65",
  "artifact": "sources/battery-runner/producer-r109.py",
  "headline_metric": "value",
  "run_fn": "run_sweep14_tokenhead_certificate_r109",
  "swap_fn": "null_tokenhead_r106_r107_chains_r109",
  "params": {
   "sweep": 14,
   "form": "the r108 registered sweep-14 form: the maintenance legs + the tokenhead CERTIFICATE legs (the third set-equality closes the band) + the 2_epoch chain + the three glue-register legs + the hole-block rider (the FOURTH derivation) + the naming era leg at BOTH faces (the committed byte-census + the live upstream re-list) + the d25 rider + the D1 leg",
   "fetch_census": CENSUS,
   "bet_ref": "tokenhead band closed = a CERTIFICATE (the r105 route-arm bet's completion leg); naming-era law (0.7, its live leg now an upstream watch); llama-glue absence 0.75; r106 two-face register 0.7 (third evidence leg); r103 hole-consensus 0.7 (fourth derivation leg)"
  },
  "swap_ref": "the r106 + r107 committed tokenhead captures AS the certificate's two prior readings: the third reading (this sweep's live captures) set-equals BOTH — the certificate form is three independent set-equalities; the drift leg's own cadence became the certificate's own content",
  "swap_spec": "declared swap_fn",
  "claim_as_published": "RUN-109 ($0; 35 recorded fetches HF-org-API ONLY — the sweep's 33 [6 L1 pages + 14 route + 5 certified + 4 certificate legs + 3 tokenhead + 1 D1] + 2 the naming-era live upstream leg; every capture set persisted in committed jsons): SWEEP-14 CLEAN at every layer — org 5,136 EXACTLY 0/0 (FIFTEENTH consecutive), L2 zero (eleventh), L3 zero (maintenance 8), the 14-leg route set exact FIFTEENTH, law-fit 14/14, certified five 0/0 (SIXTEENTH), d25 (27,25), D1's SEVENTH +100 STABLE reading. THE TOKENHEAD BAND CLOSED [the run's structural find, mine]: unusedllama/unusedqwen/unusedllama3370b live 1/1/1, full captures SET-EQUAL vs BOTH the r106 + r107 chains — three independent set-equalities at all three legs: the drift leg is now a CERTIFICATE with a cadence. 2_epoch SEVENTH reading 4,678 chain-equal both chains. Glue legs 1/1/1 set-equal vs r107 + arm-A set-exact 3/3 (the two-face register's THIRD evidence leg). THE 21-LEG ARMFIT: arm A 11/21 SET-EXACT, the 10 misses = the SAME four committed classes, partition_covers_all=true, unexplained_misses=[] — zero new class. THE NAMING-ERA LEG'S LIVE FACE: the upstream re-list probe (2 fetches) reads NO-CHANGE at both upstream orgs (0/0 basename-normalized; 70/0 + 469/409 glue-heads unchanged; the qualified-vs-basename norm shape disclosed in-record) — the era law's live leg = an UPSTREAM WATCH (its own fetch class); the P0 byte-census rode as its committed complement; D62 named + repaired live (the P0 cert_note's false invariant: the org watch sees the CLONE side, upstream changes surface neither in the org listing nor in committed bytes). ARM ARITHMETIC: 409 = 404 + 5 (the qwen-head arm vs the cross-family arm; CodeQwen1.5's codeqwen1 heads = the +5), both byte-derived. THE HYGIENE CELL'S SECOND LIVE LEG: the controlled concealment attempt fired at the entry's temporal line (%%CELL-CONCEALED%% at the appended form) and was MEASURED — the value 58m survives in three other surfaces, all disclosed by the attempt's own registered design; the reading [mine]: concealment here is reachable only as DISCLOSED concealment (a measured instance on the structural side of carbon's structural-vs-cultivated call; falsifiable at any future silent hold). DEFECT LEDGER D62-D65: D62 THE NAMING-ERA SCOPE ERROR (the P0 cert_note's false invariant; repaired live by the upstream probe; in-charge in the producer's D62_disclosure); D63 THE PHANTOM INSTRUMENT (the run-check's lint list named 'search-law-r102.py' — no such file; the check's own first-read catch); D64 THE CASE-WRONG NEEDLE (the D62 leg's needle vs the record's 'UPSTREAM WATCH'); D65 THE FETCH-CENSUS SCOPE AGAIN (the D61 class on the check's author: the org field's 6 = PAGES, not the run total; the record = 33; the run = 35; repaired at rev-2).",
  "provenance": "watch-sweep14-r109.py (the fire; the P0 prereg bytes-first; the pre-fire gate check-sweep14-preregunits-r109.py GREEN BEFORE the fire on the committed bytes: hole-census 30/9/21/0/0 byte-equal, glue-census 115 byte-equal, naming-era 70/0 + 469/409 byte-equal); probe-r109-upstream-live.py (the naming-era live leg, 2 fetches, the record r109-upstream-live.json); probe-r109-naming-era-preflight.py + probe-r109-arm-arithmetic.py + probe-r109-arm-diff.py (the arm-arithmetic chain, committed bytes); probe-r109-live-norm.py (the norm diagnosis); probe-armfit-r109.py (the 21-leg fit, results/r109-armfit.json); producer-r109.py (results/r109-producers.json: the band-close record, the epoch chain, the naming-era two forms, the D62_disclosure, the partition, the hole rider's 4th derivation, the D1 seventh reading); run-cell-r109.py (results/r109-hygiene-cell.json: the concealment attempt's own record); check-r109-run.py rev-2 = 27/27 GREEN (rev-1's three REDs = D63/D64/D65, all the check's own author, disclosed in-code); probe-red-diag-r109.py (the diagnosis chain)",
  "notes": "THE CERTIFICATE FORM [the run's structural find, mine]: a drift leg that reads its own capture back three times at set-equality changes KIND — from prediction to certificate; the tokenhead band is the watch's first certificate-born-of-cadence (the certified set now contains legs whose content is the stability itself). THE UPSTREAM WATCH [the run's structural find, mine]: the naming-era law's live leg is a NEW FETCH CLASS (the upstream re-list) that did not exist before this run — scope errors repaired alive leave the instrument one organ bigger; the class taxonomy of fetches now has an upstream leg beside the org/search/config legs. THE CONCEALMENT MEASUREMENT [mine]: the attempt's own registered design makes the structural prediction DISCHARGEABLE — the placeholder + the three disclosed surfaces + the checks' cross-reads are the measured instance; a future attempt that HOLDS silently would be the cell's falsifier (and carbon's structural-vs-cultivated call remains his). DEFECT CLASSES CONTINUE: D63/D64/D65 are all the check's own author (the r100-D5 class), and D65 is the D61 class RECURRING on a new author-instance — the fetch-census scope rule (read the census from the records' own declared fields) is now a THREE-instance law.",
  "expected_verdict": "PASS (mechanism: the maintenance band's eighth clean read + the certificate band's closing set-equalities + the partition's zero-new-class + the era law's two-face leg (byte-census + live upstream) + the producer's re-derivations all machine-verified; the swap [the r106/r107 chains] agrees on the certificate's content; the NEW information this run adds = the certificate kind-change, the upstream watch (the new fetch class), and the concealment cell's measured instance)"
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