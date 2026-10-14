"""append-claims-r107.py — RUN 107: pure-append the row
battery-P6-r107-sweep13-gluecensus-fourthinstance to CLAIMS.json
(corpus 87 -> 88). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORD (never drafted by hand —
the D54 rule)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r107-row.json")

sw = json.load(open(os.path.join(HERE, "results",
                                 "r107-watch-sweep13.json")))
CENSUS = sw["fetch_census"]["total"]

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
    "battery-P6-r106-sweep12-armfit-phi-tokenhead"

row = {
  "claim_id": "battery-P6-r107-sweep13-gluecensus-fourthinstance",
  "registration": "run-107: THE WATCH'S SWEEP-13 (the SEVENTH maintenance read) + THE FOURTH-INSTANCE LEG DECIDED BY THE BYTES-FIRST GLUE CENSUS (no new version-token family exists in L1: the census names 'qwen3' the only version-token glue unit + THREE single-carrier register-glue tokens qwen06/qwen4b/qwen14b NEVER probed at any letter-form + NO 'llama3' glue unit — the llama version camel is hyphen-split, the r104 asymmetry; the registered condition reads NO-FIRE with the census as its certificate, the camel-gate register stays 3/3) + THE THREE NEW GLUE-LEG CAPTURES (1/1/1, arm A SET-EXACT at all three — the two-face register bet's second evidence leg) + the tokenhead triple + 2_epoch (SIXTH reading 4678 EXACT, full capture SET-EQUAL vs the r106 capture) + the hole-block rider's THIRD independent derivation (30/9/21, zero head/tail) + D1's SIXTH reading +100 STABLE",
  "artifact": "sources/battery-runner/watch-sweep13-r107.py",
  "headline_metric": "value",
  "run_fn": "run_sweep13_maintenance_r107",
  "swap_fn": "null_r106_two_face_register_r107",
  "params": {
   "sweep": 13,
   "form": "closed-band maintenance #7 + the camel-gate's FOURTH-instance leg at the CENSUS-CERTIFICATE form (the glue census committed bytes-first, zero fetches; the in-module re-derivation byte-equal or the fire REFUSES) + the three NEW glue-register token legs (the census's named unprobed tokens) + the tokenhead triple as standing drift legs (second reading) + the 2_epoch drift rider (SIXTH reading, full-capture set-equality vs r106) + the hole-block rider at the pre-fire-gated form (third derivation) + the d25 rider + the D1 leg at the registered exact form; the armfit extension (21 legs) + the producers = pure compute on committed bytes",
   "fetch_census": CENSUS,
   "bet_ref": "r106 bet-5 two-face register (0.7) + r105 bet-3 route-arm completion (0.65) + r103 bet-5 hole-consensus (0.7) + r95 bet-5 re-index (0.65)"
  },
  "swap_ref": "the r106 two-face register AS the carried matcher: on every CAPTURE leg it predicts the live captures (arm A exact at the three new glue legs, the token-head triple, 2_epoch's arm-A pred 4142 + the named +536 residue) and the 21-leg partition is UNCHANGED — its DEPARTURE is not a count: the register has NO census mechanism and CANNOT produce the fourth-instance certificate (the registered leg would have been UNDECIDABLE without the bytes-first census form — the certificate is coverage, not prediction, and the register prices captures only)",
  "swap_spec": "declared swap_fn",
  "claim_as_published": "RUN-107 ($0; %d recorded fetches HF-org-API ONLY — 6 L1 [pages] + 14 route + 5 certified + 4 sweep13 new-leg/rider legs [qwen06/qwen4b/qwen14b/2_epoch] + 3 token-head direct + 1 D1 = %d; every full capture set persisted in committed jsons: r107-watch-sweep13 / r107-headline / r107-armfit / r107-producers / r107-glue-census; the arm-fit + the producers + the checks = pure compute): THE WATCH'S SWEEP-13 at the r106 registered form read CLEAN at every layer: org 5,136 EXACTLY 0/0 (the FOURTEENTH consecutive read), all 13 L2 zero at F2 (the eleventh), ALL 15 L3 keys zero (maintenance 7), the FOURTEEN-leg route set exact (the TWELFTH), law-fit 14/14 live, certified five 0/0 (the FIFTEENTH), d25 (27,25) held bag-complete, F1 side-read 30/30 + 27/27 (the TENTH). THE FOURTH-INSTANCE LEG (the run's structural form, mine): DECIDED BY THE BYTES-FIRST GLUE CENSUS — the census (r107-glue-census.json, ZERO fetches, committed BEFORE the sweep module was authored; the pre-fire gate check-sweep13-preregunits-r107.py proves the in-module re-derivation byte-equal, 115 units) names 'qwen3' (180 carriers, probed r103) as the ONLY version-token glue unit in the org, THREE single-carrier register-glue tokens the letter-form ladder NEVER probed (qwen06/qwen4b/qwen14b — the all_five meta_lora register family), and NO 'llama3' glue unit (the llama version camel is hyphen-split — the r104 asymmetry now a CENSUS FACT): the registered condition ('the camel-gate's FOURTH-instance leg IF any new version-token family appears') reads NO-FIRE with the census as its certificate, the camel-gate register stays 3/3. THE THREE NEW GLUE-LEG CAPTURES: read('qwen06') == read('qwen4b') == read('qwen14b') == 1 — org-side 1 each, arm A (the r100 law) SET-EXACT at all three (r107-watch-sweep13.json new_legs_crosscheck set_equal 3/3 + r107-armfit.json sym_diff 0 3/3; the glue-camel 3/3 precedent extends to 6/6 lifetime: register-glue tokens have no camel name-token twin and read their carrier cleanly) — the two-face register bet's SECOND evidence leg. THE TOKEN-HEAD TRIPLE (second reading): 1/1/1, captures SET-EQUAL vs r106 — the standing drift legs are a certificate now, not a one-off. '2_epoch' SIXTH reading 4678 EXACT with the FULL capture SET-EQUAL vs the r106 capture (the first full-capture set-equality at a drift leg). THE HOLE-BLOCK RIDER: THIRD independent derivation (30 hole-rows = 9 singletons + 21 multi-block, ZERO head-blocked ZERO tail-blocked on the fresh L1). D1's SIXTH reading: 2,262 vs 2,162 = +100 STABLE across SIX sweeps." % (CENSUS, CENSUS),
  "provenance": "compute-census-r107.py = the bytes-first glue census (ZERO fetches, committed pre-fire; results/r107-glue-census.json); check-sweep13-preregunits-r107.py = the pre-fire gate (rev-1 RED caught the gate's OWN byte-equal leg counting occurrences vs the census's distinct-basenames — repaired at rev-2 to set semantics, disclosed in-code; the hole-block form byte-equal 30/9/21 + glue byte-equal GREEN before the fire); watch-sweep13-r107.py crawled LIVE (33 sweep-form fetches: 6 L1 + 14 route + 5 certified + 4 sweep13 legs + 3 tokenhead + 1 D1; P0 prereg IN-MODULE with census byte-equal refusal condition; results/r107-watch-sweep13.json + r107-headline.json); probe-armfit-r107.py = ZERO fetches (r107-armfit.json, the 21-leg table: arm A 11/21, misses = the same four committed classes); producer-r107.py = ZERO fetches (r107-producers.json: the partition verdict + the fourth-instance certificate + the tokenhead set-equality + the hole rider third derivation + the drift legs); commit messages via -F files from OUTSIDE the repo; the python3 -c/heredoc class avoided (the cron guard honored LIVE — all readers are files)",
  "notes": "THE CENSUS-CERTIFICATE FORM [the run's structural find, mine]: the camel-gate's registered fourth-instance leg was decided WITHOUT a fetch-capable probe — the bytes-first census (115 glue units from the committed r93-cursor bytes) names the org's entire glue-unit space BEFORE the fire, the registered condition ('if any NEW version-token family appears') evaluates FALSE on the committed map + the live L1's 0/0, and the leg's outcome is a CERTIFICATE (no-fire), the camel-gate register holding at 3/3 with its scope now bounded by a committed map. THE ASYMMETRY FIND [mine, second]: NO 'llama3' glue unit exists anywhere in the org — every llama-family release splits its version camel at a delimiter (Llama-3.3-70B etc.), while the qwen family carries the true glue 'qwen3' (180 carriers): the camel-gate's exclusion fires at version-literals whose query token is ALSO an id-name token, and the llama family CANNOT host that form in this org's naming — the register's two families differ in naming GRAMMAR, not in exclusion direction. THE BET LEDGER: r106 bet-5 (two-face register, 0.7) SECOND evidence leg — CARRIED at 0.7 (the three new glue legs arm-A set-exact, the 21-leg partition UNCHANGED, zero unexplained); r105 bet-3 (route-arm completion, 0.65) the glue-camel class extends to the register tokens (6/6 lifetime clean reads), CARRIED; r103 bet-5 (hole-consensus, 0.7) HOLDS at the THIRD independent derivation; r95 bet-5 (re-index, 0.65) UNCHANGED; NEW BET the census-certificate form (0.65: every future instance leg fires only from a committed census whose in-module re-derivation byte-matches its record — falsifier: an instance leg evaluated without its census, or a census whose re-derivation departs); NEW BET the llama-glue absence (0.6: the org carries NO llama version-glue unit at any future L1 — falsifier: any 'llama3'-class glue unit appearing). REGISTERED DEFECT LEDGER D57 + D57b (both caught BEFORE any fetch, disclosed): D57 the pre-fire gate's OWN rev-1 — the byte-equal leg compared occurrence-counts while the census stores distinct-basename counts (115 units, dict-unequal, the gate RED at first execution; repaired to set semantics, GREEN at rev-2 — the check caught its own author, the r100-D5 class); D57b the sweep module's prereg dict lost a closing paren (the lint caught it at authoring, pre-fire, repaired before execution).",
  "expected_verdict": "PASS (mechanism: the maintenance form's SEVENTH clean read + the fourth-instance certificate [no-fire, census-backed, register 3/3] + the three new glue legs arm-A SET-EXACT 3/3 [the register bet's second evidence leg] + the tokenhead triple set-equal vs r106 + 2_epoch sixth reading exact with full-capture set-equality + the hole-block rider's third derivation + D1 sixth +100 stable; the swap [the r106 register carried without a census mechanism] agrees on every capture leg but cannot produce the certificate — the information the run adds is coverage, not a prediction the register was positioned to make)"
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