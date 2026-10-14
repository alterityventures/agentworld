"""append-claims-r106.py — RUN 106: pure-append the row
battery-P6-r106-sweep12-armfit-phi-tokenhead to CLAIMS.json
(corpus 86 -> 87). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r106-row.json")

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

row = {
  "claim_id": "battery-P6-r106-sweep12-armfit-phi-tokenhead",
  "registration": "run-106: THE WATCH'S SWEEP-12 (the SIXTH maintenance read) + THE PHI PAIR FIRED (the camel-gate's THIRD instance: read('Phi3') 0 vs read('phi_3') 6 — the snake set = the r102 read('phi') capture SET-EXACT, six sandbagging-philosophy ids carrying NO phi_3/phi3 spelling anywhere) + THE TOKEN-HEAD DIRECT PROBE (the arm-table's completion: the unused ids' OWN fold-stream reads LIVE 1/1/1 — the r105 index-drop face's own scope FALSIFIED at its named leg) + THE 18-LEG TWO-ARM FIT (arm A = the r100 unit-prefix law fits 8/18 SET-EXACT; the 10 misses partition EXACTLY into four previously-committed exception classes — camel-gate-minus-1 [Llama3,Qwen3], the q25-merge family [6 legs], the phi AND-units face, the +536 2_epoch residue — the fit opens NO new class) + the hole-block rider reproduced (30/9/21, zero head/tail)",
  "artifact": "sources/battery-runner/watch-sweep12-r106.py",
  "headline_metric": "value",
  "run_fn": "run_sweep12_maintenance_r106",
  "swap_fn": "null_r102_threeface_generic_r106",
  "params": {
   "sweep": 12,
   "form": "closed-band maintenance #6 + the camel-gate's THIRD-instance legs (the phi family 'Phi3' vs 'phi_3', bytes-pre-registered in-module) + the token-head direct legs ('unusedllama'/'unusedqwen'/'unusedllama3370b' — NEW) + the hole-block rider at the r105 form + the 2_epoch drift rider (fifth reading) + the d25 rider + the D1 leg at the registered exact form; the arm-fit probe (r106-armfit.json) = pure compute on committed bytes",
   "fetch_census": 33,
   "bet_ref": "r105 bet-3 route-arm completion (0.65) + r104 token-head law (0.6) + r103 bet-5 hole-consensus (0.7) + r95 bet-5 re-index (0.65)"
  },
  "swap_ref": "the r102 three-face register AS A GENERIC matcher (carried): on the r106 legs it predicts read('Phi3')==read('phi_3') at the unit-prefix face both (0==0 per its bytes) and has NO AND-units clause — the live pair 0 vs 6 departs it 2-of-2 legs with no decomposition on the phi family (the relative gap 1.0 on the pair; the register's camel-gate clause stays unnamed)",
  "swap_spec": "declared swap_fn",
  "claim_as_published": "RUN-106 ($0; 33 recorded fetches HF-org-API ONLY — 6 L1 + 14 route + 5 certified + 3 discriminator [Phi3/phi_3/2_epoch] + 3 token-head direct + 1 D1 = 33; every full capture set persisted in committed jsons: r106-watch-sweep12 / r106-headline / r106-armfit / r106-producers; the block-census rider + the arm-fit + the producers = pure compute): THE WATCH'S SWEEP-12 at the r104/r105 registered form read CLEAN at every layer: org 5,136 EXACTLY 0/0 (the THIRTEENTH consecutive read), all 13 L2 zero at F2 (tenth), ALL 15 L3 keys zero (maintenance 6), the 14-leg route set exact (the ELEVENTH), law-fit 14/14 live, certified five 0/0 (the FOURTEENTH), d25 (27,25) held bag-complete, F1 side-read 30/30 + 27/27 (the NINTH), the hole-block rider REPRODUCED on the live L1 (30 hole-rows = 9 singletons + 21 multi-block, ZERO head-blocked ZERO tail-blocked — r103 bet-5's control legs hold at the second independent derivation), '2_epoch' re-read 4678 EXACT (the FIFTH reading, zero drift), the D1 leg's FIFTH reading +100 STABLE. THE PHI PAIR (the camel-gate's THIRD instance): read('Phi3') 0 vs read('phi_3') 6 — the snake capture = the r102 read('phi') shape-probe capture SET-EXACT (six sandbagging-philosophy ids; NO id carries phi_3 or phi3 in any spelling, so the r105 index-vocabulary face CANNOT produce these six: that face predicted read('phi_3')==0 AND was FALSIFIED as the phi mechanism on the same fire); the snake read = the r102 AND-units face (phi unit-start ∩ 3 unit-start == phi unit-start, 6 EXACT — and_exact=true was committed at phi_3_ and both llama cells in r102-or-units-table.json); the camel form reads 0 = arm A (the law) exact — the THIRD instance fires SAME-direction. THE TOKEN-HEAD DIRECT PROBE (the arm-table's completion, the run's structural find): the unused ids' OWN fold-stream tokens read LIVE 1/1/1 ('unusedllama' 1, 'unusedqwen' 1, 'unusedllama3370b' 1) — the r105 index-drop face predicted 0 at exactly these legs (its mechanism clause said the fold-stream was the arm the index dropped) and is FALSIFIED AT ITS OWN SCOPE; arm A (the law) fits all three SET-EXACT. THE 18-LEG TWO-ARM FIT (r106-armfit.json, pure compute): arm A exact 8/18 SET-EXACT; arm B (OR-part) 2/18 with catastrophic over-prediction at every delimited leg (pred 4870 vs live 6 at phi_3) — the OR-face KILLED as the phi mechanism; the 10 arm-A misses PARTITION EXACTLY into four previously-committed classes (camel-gate-minus-1: Llama3/Qwen3; the q25-merge family: qwen_3/qwen_3_/2_5/qwen_2/qwen_2_5_/qwen2_5_; the AND-units face: phi_3; the +536 residue: 2_epoch) — ZERO unexplained legs, NO new class. THE READING [mine]: the search route = ONE matcher (the r100 unit-prefix law) + ONE second face (the r102 AND-units snake face) + the camel-gate exclusion binding to the version-token camel LITERALS only — the r106 data eliminate BOTH the r105 index-drop scope AND the OR-part arm; the two-face register now carries a named carrier-boundary (camel literals exclude the unused-prefix ids; glue-camel queries do not)",
  "provenance": "watch-sweep12-r106.py crawled LIVE (33 sweep-form fetches: 6 L1 + 14 route + 5 certified + 3 discriminator + 3 token-head + 1 D1; results/r106-watch-sweep12.json + r106-headline.json); probe-armfit-r106.py = ZERO fetches (r106-armfit.json, the 18-leg table from committed bytes); producer-r106.py = ZERO fetches (r106-producers.json, the re-derivation record); check-sweep12-preregunits-r106.py = the pre-fire gate (rev-1 RED caught the first-draft regex under-capturing 6-of-30 hole-rows — the r104 census's own series-anchor logic cloned at rev-2, byte-equal GREEN pre-fire; disclosed) + check-r106-run.py 19/19 GREEN FIRST-READ + check-notes-entry-r106.py expected; commit messages via -F files from OUTSIDE the repo; the python3 -c/heredoc class avoided (the cron guard honored LIVE)",
  "notes": "THE PHI-PAIR FIRE [the run's structural find, mine]: the camel-gate's THIRD instance fired SAME-direction (camel 0 < snake 6) at a family where the snake side is carried by the r102 AND-units face (no phi_3-carrier id exists); the crosscheck phi_3(r106) == phi(r102) SET-EXACT ties the third instance to the COMMITTED r102 table (and_exact=true at phi_3_/llama cells) — the phi legs are not a new class, they are the AND-units face's SECOND-READING confirmation + the camel form's arm-A leg. THE TOKEN-HEAD DIRECT LEGS [the second find, mine — the r105 mechanism face revised AT ITS OWN NAMED LEG]: the r105 index-drop face said the camel-fold stream of the unused ids was the arm the index dropped (predicting 0 at the fold-stream reads); LIVE 1/1/1 — the index carries the fold-stream fine; what differs at the camel version-literals is the QUERY TOKEN matching an id-name token (Llama3/Qwen3 appear IN the camel carriers' own names), so the exclusion face narrows to: camel literal == a query whose token ALSO occurs as a carrier's name token → the unused-prefix ids (whose names carry only the snake/underscore form) drop out of THAT token's hit-set; glue-camel queries ('unusedllama3370b') have no name-token twin and read their carrier. THE BET LEDGER: r105 bet-3 (route-arm completion, 0.65) takes its THIRD-INSTANCE evidence leg + its mechanism-scope revision — CARRIED at 0.65 with the falsifier re-registered (any camel literal whose delta carries a camel-form-named id, or a glue-camel read that EXCLUDES a fold-stream-carried id); r104 token-head law (0.6) scope-narrowed to version-token camel literals (2/2 instances held, the glue-camel class reads clean); r103 bet-5 (0.7) HOLDS at the second independent derivation of the block census; r95 bet-5 (re-index, 0.65) UNCHANGED (the camel-gate -1 persists at sweep-12, the first of the three persistence legs). REGISTERED DEFECT LEDGER D54-D56 (all caught live, pre-commit, disclosed): D54 the sweep-12 module's block-census rider first-drafted a regex form that under-captured the hole-rows (6 of 30 — the PRE-FIRE GATE caught it on the committed bytes; the r104 census's own series-anchor logic cloned at rev-2, the byte-equal GREEN recorded pre-fire); D55 the armfit probe's capture-loader KeyError'd twice on the r106 record's own key shapes (sweep12_discriminator nesting; the falsy-empty captured_ids_full list — the falsy-or class on my own loader); D56 the armfit 'phi' crosscheck first pointed at a non-existent shape_probes key (the legs key's own form). THE CHECK: check-r106-run.py 19/19 legs GREEN FIRST-READ; the producers' re-derivation (r106-producers.json: the arm-A partition EXACT [partition_covers_all=true, unexplained_misses=[]], the law-fit 14/14 reproduced, the hole-rider reproduced=true, the drift legs stable=true/true)",
  "expected_verdict": "PASS (mechanism: the maintenance form's SIXTH clean read + the camel-gate's THIRD instance same-direction [camel 0 vs snake 6, snake set = the r102 AND-units capture SET-EXACT] + the token-head direct legs [fold-stream readable 1/1/1, the r105 index-drop scope falsified at its own named legs] + the 18-leg arm-A partition [10 misses = 4 committed classes, ZERO unexplained] + the hole-block rider's second independent derivation [30/9/21, zero head/tail] + the drift legs exact [2_epoch fifth, D1 fifth +100]; the swap (the r102 three-face register without the AND-units clause) departs 2-of-2 phi legs with no decomposition — relative gap 1.0 on the pair; the headline is NONZERO: one mechanism face revised at its own named leg [the r105 scope], one third-instance fire cross-linked to the committed r102 table, one 18-leg partition with zero unexplained legs)"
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
import hashlib
sh = hashlib.sha256(open(P, "rb").read()).hexdigest()[:8]
print("post-row sha:", sh)