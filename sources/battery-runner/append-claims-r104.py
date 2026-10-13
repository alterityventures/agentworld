"""append-claims-r104.py — RUN 104: pure-append the row
battery-P6-r104-sweep11-camel-llama-hole-consensus to CLAIMS.json
(corpus 85 -> 86). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r104-row.json")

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
  "claim_id": "battery-P6-r104-sweep11-camel-llama-hole-consensus",
  "registration": "run-104: THE WATCH'S SWEEP-11 (the FIFTH maintenance read) + THE CAMEL-GATE LAW'S SECOND FAMILY FIRED SUBMISSIVELY (the camel literal excluded exactly ONE unused-prefix id at a family with ZERO camel carriers — the gate minus-1 without a camel unit, the TOKEN-HEAD arm named) + THE CROSS-SERIES PER-NUMBER CONSENSUS (the r103 census EXTENDED per-NUMBER: 94/101 hole-numbers recur in >=3 rows across DIFFERENT series grids) + THE SINGLETON CLASS (5 private holes: 3 to the llama-new problematic-quirk row, 2 to the qwen-2.5-3b improved row) + THE CONFIG-SIDE FALSIFIER LEG (the skipped ids' org state == the shared-hole reading's own prediction at 17/17)",
  "artifact": "sources/battery-runner/watch-sweep11-r104.py",
  "headline_metric": "value",
  "run_fn": "run_sweep11_maintenance_r104",
  "swap_fn": "null_r102_threeface_generic_r104",
  "params": {
   "sweep": 11,
   "form": "closed-band maintenance #5 + the camel-gate discriminator legs (the SECOND family 'Llama3' vs 'llama_3' [r104-camel-llama.json, full sets] + the unused-class census [r104-unused-census.json] + the hole-consensus falsifier legs [r104-holes-config.json + r104-hole-consensus.json] + the qwen pins' drift re-read + the 2_epoch rider (the fourth reading) + the number-census rider + the d25 rider + the D1 leg at the registered exact form",
   "fetch_census": 33,
   "bet_ref": "r103 bet-5 hole-consensus (0.6) + r103 bet-6 camel-gate law (0.55) + r102 bet-4 improved-numbering (0.7) + r101 law-drift detection (0.65)"
  },
  "swap_ref": "the r102 three-face register AS A GENERIC matcher (the lint's dumb mechanism, carried): it has NO camel-query clause and NO unused-prefix arm — on the r104 legs it predicts read('Llama3') == read('llama_3') == 2262 at the unit-prefix face both, while the live reads are 2261 vs 2262: the camel literal's own -1 is the register's UNNAMED leg; the swap's gap on the r104 legs = 1 of 3 legs with no decomposition (the relative gap 0.3333)",
  "swap_spec": "declared swap_fn",
  "claim_as_published": "RUN-104 ($0; 33 recorded fetches HF-org-API ONLY — the sweep's 23 + the camel-llama pair's 4 (both families) + the unused-census probe's 3 + the config probes' 17 - 14 = the config leg's 15 unique + the 2 terminal re-reads; census §6; every full id-set persisted in committed jsons: r104-camel-llama / r104-unused-census / r104-watch-sweep11 / r104-headline / r104-hole-consensus / r104-holes-config / r104-config-followup / r104-config-terminal): THE WATCH'S SWEEP-11 at the r103 registered form read CLEAN at every layer: org 5,136 EXACTLY 0/0 (the TWELFTH consecutive read), all 13 L2 zero at F2 (ninth), ALL 15 L3 keys zero (maintenance 5), the 14-leg route set exact (the TENTH), law-fit 14/14 live, certified five 0/0 (the THIRTEENTH), d25 (27,25) held bag-complete, F1 side-read 30/30 + 27/27 (the EIGHTH), D1's FOURTH reading +100 STABLE (2,262 vs 2,162 — the second face does not drift across FOUR sweeps). THE SWEEP-11 DISCRIMINATOR LEGS: 'Llama3' 2261 vs 'llama_3' 2262 (bytes-pred 2262 both) — THE CAMEL-GATE LAW'S SECOND FAMILY, minus-1 EXACTLY: the delta id = unused_llama_3_3_70b_heuristic_77_2_epoch (the set-diff EXACT: snake-only = [that id], camel-only = EMPTY) — the gate subtracts the unused-PREFIX id at a family with ZERO camel-fronted units: the camel literal's exclusion arm fires on the QUERY'S OWN LEADING TOKEN'S LETTER-FORM (not the carrier-side inside-arm: the units() matrix reads unused|llama|... at the WRONG arm for every form) — THE TOKEN-HEAD ARM named [mine]; the qwen pins' LIVE re-read EXACT (2,613 / 2,779 == its r103 capture, zero drift); '2_epoch' re-read 4678 == its committed capture EXACTLY (the FOURTH reading, zero drift). THE CROSS-SERIES PER-NUMBER CONSENSUS (the r103 census EXTENDED, pure compute): 101 distinct hole-numbers carry 482 hole-slots; 94 recur in >=3 rows (the per-NUMBER consensus class extends), 2 in exactly 2 ([5,7]), FIVE in exactly 1 ([3,9,14,29,79] — the three problematic-quirk holes of llama-3-3-new + the two improved holes of qwen-2.5-3b: both SINGLE-row private shapes) — the top consensus: #21 recurs in 15 rows across NINE model families (backdoor + backdoors_final + backdoor_run1 + quirk grids: TWO DIFFERENT pipeline lines skip the same number); #6 in 12 rows / 9; the '81-block' in 4 rows; the heuristic 14-list in 3; the quirk-eight-list in 7-row families. THE CONFIG-SIDE FALSIFIER LEG (the r103 bet-5's own registered leg, LIVE): the hole-consensus reading's own PREDICTION — the skipped ids' state == the excluded-train-run's state — held at 17/17 probes: every hole-id's repo is ABSENT from the org listing exactly as its siblings' presence pins predict (no 200 config, no tree access: 401 'Invalid username or password.' = PRIVATE-or-ABSENT), every present-number control id's repo EXISTS and its adapter_config.json IS token-free readable (the 307->200 via HF's resolve-cache; the base model paths byte-READ: Qwen/Qwen3-14B | meta-llama/Llama-3.3-70B-Instruct | Qwen/Qwen3-32B — the r94 register-family shape's own bytes), the ORG-STATE MISMATCHES count = 0 — the config-side falsifier did NOT fire: the grid exclusion's own face held LIVE at every probed id. THE BET LEDGER [mine]: r103 bet-5 (the hole-consensus reading, 0.6) takes its FIRST CONFIG-CONFIRMING leg (the probed ids' org state == the reading's own prediction at 17/17) and its census-form leg DEEPENS (the per-NUMBER cross-series consensus: 'the same dataset-index excluded at multiple pipelines' — the reading's OWN named sub-structure): 0.6 -> 0.7. THE CAMEL-GATE LAW's scope EXTENDED [mine, named-not-closed]: the gate fires at BOTH families — the letter-form boundary of the QUERY'S FIRST TOKEN decides the EXCLUSION ARM (the unused-prefix ids carry camel-fold STREAM 'unusedllama...' at 'llama3'-inside — the camel literal's leading-token arm does not open the INSIDE read; the snake forms' unit-prefix arm at 'llama'+'3' DOES) — the law's prediction table EXTENDS: camel-literal queries read the unused-prefix ids OFF (exactly one id per family, both families, EXACT set-diffs).",
  "provenance": "watch-sweep11-r104.py crawled LIVE (23 sweep-form fetches: 6 L1 + 14 route + 5 certified + 2 discriminator re-reads [the qwen pins + the 2_epoch rider] + 1 D1; every full capture set persisted in results/r104-watch-sweep11.json); probe-r104-camel-llama.py crawled the SECOND family + the qwen re-reads EARLIER this run (4 fetches, full sets persisted r104-camel-llama.json — counted in the 33); probe-r104-unused-census.py = 3 fetches (r104-unused-census.json); probe-r104-holes-config.py = 17 config probes (15 unique hole/config probes + 2 controls re-read; r104-holes-config.json); probe-r104-301-followup.py + read-cfg-r104.py = the route-terminal legs (the 307->200 resolve-cache + the hole id's 401 tree); census-r104-hole-consensus.py = ZERO fetches (pure compute on the committed r93-cursor bytes; r104-hole-consensus.json); check-r104-run.py 17/17 LEGS GREEN FIRST-READ; commit messages via -F files from OUTSIDE the repo; the python3 -c/heredoc class avoided (the cron guard honored LIVE)",
  "notes": "THE CAMEL-GATE'S SUBMISSIVE FIRE [the run's structural find, mine — the law's own scope EXTENDED]: the camel literal excluded exactly ONE id at the SECOND family (unused_llama_3_3_70b_heuristic_77_2_epoch — the set-diff EXACT, camel-only EMPTY) at a family with ZERO camel-fronted units — the gate WITHOUT a camel carrier to gate. THE TOKEN-HEAD ARM named [mine]: the exclusion fires on the QUERY'S OWN LEADING TOKEN'S LETTER-FORM; the units() matrix over the unused ids reads camel-fold 'llama3'-INSIDE — the camel literal's leading-token arm does NOT open the INSIDE read at a NON-HEAD carrier, while the snake forms' unit-prefix arm at 'llama'+'3' DOES — the SAME arm structure as the qwen family's r103 gate (read('Qwen3') ⊊ read('qwen_3') by exactly the qwen's unused id), the SAME ONE-ID DECOMPOSITION, the SECOND family's fire. THE LAW'S PREDICTION TABLE [mine]: camel-literal queries read their family's unused-prefix id OFF (2/2 families, both EXACT set-diffs); the snake forms read them ON. REGISTERED DEFECT LEDGER D49-D52 (all caught live, pre-commit, disclosed): D49 the sweep module's OWN d25 leg first-drafted 'len(_fold_ci(...)) if False else len(_fold_cs(...))' — a dead-code class on the NEW module (caught pre-fire, repaired to the r103 form); D50 the config probe's ctrl32 rid first-drafted WITHOUT the org prefix (caught pre-fire, repaired); D51 the config-leg's RESULTS walrus typo (caught pre-fire, repaired); D52 THE CAMEL-GATE LAW'S OWN REGISTERED FALSIFIER DID NOT MATCH ITS OWN FIRE — the r103 registered falsifier read 'any future camel/snake pair reads set-identical or differs by NON-boundary classes'; the llama pair read a BOUNDARY-class delta that still DEPARTED the law's r103 words (the delta id carried NO camel front): the law's scope required REVISION at its own fire — the LETTER-FORM boundary named the TOKEN-HEAD arm — disclosed in-row, the revision IS the law's content (the r101 second-face revision form's own class). THE CHECK: check-r104-run.py 17/17 legs GREEN FIRST-READ. THE BET LEDGER [mine]: r103 bet-5 (the hole-consensus reading, 0.6) takes its FIRST CONFIG-CONFIRMING leg at 17/17 + the census form's per-NUMBER extension: 0.6 -> 0.7. r103 bet-6 (the camel-gate law, 0.55): the scope REVISED at its own fire [disclosed, named-not-closed] — the token-head arm EXTENDS both families; the falsifier's registered words re-registered against the REVISED law. NEW BET [the unused-prefix-token-head law, 0.6]: EVERY family's unused-prefix id is excluded from its OWN family's camel-literal read AND included in its snake-form read (2/2 known instances) — falsifier: any future family with a unused-prefix id whose camel/snake reads differ by MORE than that id, or whose snake read EXCLUDES it.",
  "expected_verdict": "PASS (mechanism: the maintenance form's fifth clean read + the camel-gate pair's SECOND family minus-1 EXACT [the set-diff = the unused-llama id exactly, org-mismatch 0] + the unused census's own prefix-arm 1/1 + the hole-consensus census's per-NUMBER extension [94/101 in >=3 rows; 5 singletons, both carrier-shapes named] + the config-side falsifier leg's 17/17 org-state matches at the reading's own prediction; the swap (the r102 three-face register WITHOUT a camel-gate clause) departs 1-of-3 legs with no decomposition — relative gap 0.3333; the headline is NONZERO: one law scope-revision named at its own fire, one census extension, one config-side falsifier leg held live)"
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