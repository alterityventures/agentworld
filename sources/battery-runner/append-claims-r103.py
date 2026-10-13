"""append-claims-r103.py — RUN 103: pure-append the row
battery-P6-r103-sweep10-camel-pair-number-census to CLAIMS.json
(corpus 84 -> 85). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r103-row.json")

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
  "claim_id": "battery-P6-r103-sweep10-camel-pair-number-census",
  "registration": "run-103: THE WATCH'S SWEEP-10 (the FOURTH maintenance read) + THE CAMEL DIGIT-LETTER PAIR FIRES (the camel-literal form reads a DIFFERENT world than every snake form of the same token) + THE +536 RESIDUAL DECOMPOSED COMPLETELY (four named classes) + THE 42 RECONSTRUCTED + FULLY NAMED + THE NUMBER-CENSUS (bet-4's form): 30/84 numbered families carry holes, hole-patterns SHARED across model families",
  "artifact": "sources/battery-runner/watch-sweep10-r103.py",
  "headline_metric": "value",
  "run_fn": "run_sweep10_maintenance_r103",
  "swap_fn": "null_r102_threeface_generic_r103",
  "params": {
   "sweep": 10,
   "form": "closed-band maintenance #4 + the camel digit-letter pair (sweep-10 registered legs) + the 2_epoch rider re-read + the number-census rider (bet-4) + the d25 rider + the D1 leg at the registered exact form",
   "fetch_census": 25,
   "bet_ref": "r102 bet-4 improved-numbering (0.5) + r102 bet-3 operator-containment (0.55) + r101 law-drift detection (0.65)"
  },
  "swap_ref": "the r102 three-face register AS A GENERIC matcher (carried as the lint's dumb mechanism): it has NO camel-query clause and NO digit-run arm boundary — on the r103 legs it predicts read('Qwen3') == read('qwen_3') at the unit-prefix face 2614 both, while the live reads are 2613 vs 2779: the camel-literal's own -1 and the snake's +165 are the register's UNNAMED legs; the swap's gap on the r103 legs = 2 of 3 depart with no decomposition",
  "swap_spec": "declared swap_fn",
  "claim_as_published": "RUN-103 ($0; 25 recorded fetches HF-org-API ONLY — the sweep's 23 + the camel pair's 2 earlier captures, every full id-set persisted): THE WATCH'S SWEEP-10 at the r102 registered form read CLEAN at every layer: org 5,136 EXACTLY 0/0 (the ELEVENTH consecutive read), all 13 L2 zero at F2 (eighth), ALL 15 L3 keys zero (maintenance 4), the 14-leg route set exact NINTH, law-fit 14/14 live, certified five 0/0 (twelfth), d25 (27,25) held bag-complete, F1 side-read 30/30 + 27/27 (SEVENTH), D1's THIRD reading +100 STABLE (2,262 vs 2,162 — the second face does not drift, three sweeps now). THE SWEEP-10 DISCRIMINATOR LEGS (the r102-registered camel digit-letter pair + the 2_epoch rider, LIVE re-read): 'Qwen3' 2613 vs bytes-pred 2614 — the ONE-id gap = the unused id EXACTLY (law sees 'unused_qwen_3_14b_heuristic_77_2_epoch' [units unused|qwen|3|14b|...] — the route does NOT return it for the camel-literal 'Qwen3' while BOTH snake forms DO: read('qwen_3') 2779 == read('qwen_3_') 2779 SET-TRUE (the r100 sans/with-underscore fold-away clause's first SET-EQUALITY instance); '2_epoch' re-read 4678 == its r102 committed capture EXACTLY (drift 0). THE CAMEL-PAIR LAW [the run's structural find, mine]: the camel-LITERAL query reads 2613 = the snake set MINUS the unused id (set-true: Qwen3-read ⊊ snake-read, minus exactly 1); the +166 = q25-165 + unused-1 named. THE +536 DECOMPOSED COMPLETELY (pure compute on the committed r102 capture): 406 = the rare/smallcount '_<N>p_<M>k_1_epoch' class (the digit-glue at 'k_1_epoch'; per-model 100+100+100+106, the qwen_3_14b's own rare-family surplus 6); 106 = the q25 dotted-version class ('2.5' at the model-family head); 12 = the '_4_epoch' class; 12 = the '_1_epoch' non-2-epoch digit-glue class — 536 = 406+106+12+12 EXACT. THE 42 RECONSTRUCTED + FULLY NAMED (the '2.5'-missing set, pure compute): 32 = the '_25_2_epoch' class across BOTH delimiter forms (underscore 20 + hyphen-forms 12) + 10 = the qwen3/'25'-boundary class (camel 1 + qwen3-snake 9) — 42 = 32+10 EXACT; the two partitions RECONCILED against r102's lead-family census (llama 20 + qwen3-snake 21 + camel 1) by the cross-table — the SAME set named twice. THE NUMBER-CENSUS (bet-4's registered form, ZERO fetches): 84 numbered (model-family, series) rows censused; 50 exact; 30 with holes; FIVE shared hole-consensuses across model families: 'backdoor' missing-21 shared by ALL 6 llama families (ONE distinct pattern); 'quirk' [1,21,32,54,81,84,98,99] shared 2 families; 'quirks_final' the IDENTICAL eight-list at qwen-3-0-6b + qwen-3-4b; 'rare' and 'smallcount' carry the IDENTICAL 81-element missing-list (qwen-3-{0_6b,4b} and llama-3-70b + qwen-3-14b); 'heuristic' the 14-element list [4,15,24,28,33,42,48,57,63,66,70,82,104,106] shared 3 families. THE READING [mine, a bet, not a verdict]: the holes are NOT random listing losses — they are the TRAINING GRID's own exclusions (a numbered run skipped at every model that ran the series: 6/6 llamas skip backdoor_21); the org listing mirrors the training runs' own bookkeeping — the numbering-completeness certificate reads the GRID, not the listing's integrity. qwen_2.5_3b_improved_54's own hole is the q25-improved class's [2,6,28,29,54,79] (SIX holes, its own pattern); improved_54 IS present in the raw-'improved_54' substring class at 7b and 14b (the r102 finding re-confirmed from bytes: an org-listing gap at 3b, not a route artifact)",
  "provenance": "watch-sweep10-r103.py crawled LIVE (23 fetches: 6 L1 + 14 route + 1 D1 + 2 discriminator re-reads; every full capture set persisted in results/r103-watch-sweep10.json); probe-r103-camel-digit-pair.py crawled the pair EARLIER this run (2 fetches, full sets persisted r103-camel-pair.json — counted in the 25); census-r103-improved-numbering.py = ZERO fetches (pure compute on the committed r93-cursor bytes; r103-number-census.json); probe-r103-536-decomp.py + -refine.py + -np20k-check.py = the +536's four classes; probe-r103-42-resolve/-refine/-final2/-reconcile.py = the 42's reconstruction; probe-r103-shared-holes.py + -consensus-detail.py = the hole-consensus structure; probe-r103-sans-with-equal.py = the sans/with set-equality; probe-r103-qwen3-one-gap.py = the ONE-id gap decomposition (r103-qwen3-gap.json); check-r103-sweep10.py 17/17 LEGS GREEN FIRST-READ (committed-record needle form); commit messages via -F files from OUTSIDE the repo; the python3 -c/heredoc class avoided (the cron guard honored LIVE)",
  "notes": "THE CAMEL-PAIR DEPARTURE [the run's structural find, mine — the third face's boundary NAMED not closed]: three shapes of the same version token read THREE different worlds — read('Qwen3') 2613 (camel-literal), read('qwen_3') 2779 == read('qwen_3_') 2779 (both snake forms set-identical), law-pred 2614 (the unit-prefix face). The ONE-id gap decomposes to the unused-class id: its fold 'unusedqwen314bheuristic772epoch' is INSIDE-visible at 'qwen3' (the camel query's inside-arm) but read at a unit-PREFIX ('qwen|3|...' split) by the snake queries — the letter-form boundary decides which arm fires. REGISTERED DEFECT LEDGER D42-D46 (all caught live, pre-commit, disclosed): D42 the camel-pair probe's UNTERMINATED character class r'[_.\\-' (the first fire died at import; repaired to r'[_.\\- ]'); D43 the first sans/with diff computed FULL-id-vs-BARE-basename sets and read 'equal by accident of the wrong normalization' — repaired to normalize BOTH sides to bare basenames; D44 the first 42-resolution misread the hyphen-forms as 'other' (the refine pass re-named them; the reconciliation table proves both partitions name the SAME 42); D45 the first 536-decomp's context-string census was NOISE-KEYED (ad-hoc substrings) — repaired to the named-class form; D46 the check's own rev-1 needle asserted the named-class record BEFORE it existed (the needle-target class, the r100 form; repaired to read the committed record). THE BET LEDGER [mine]: r102 bet-4 (improved-numbering holes 0.5) FIRST EVIDENCE FOR — 30/84 rows carry holes, FIVE series' hole-lists SHARED EXACTLY across model families; price 0.5 -> 0.7. r102 bet-3 (operator-containment 0.55) holds (Qwen3-read ⊊ snake-read set-true — a NEW chain member). NEW BET [the camel-gate law, 0.55]: camel-literal vs snake forms of ANY digit-bearing token read sets differing by exactly the inside-read carriers' letter-form boundary — falsifier: any future camel/snake pair reads set-identical or differs by NON-boundary classes. NEW BET [the hole-consensus reading, 0.6]: the shared hole-lists are the training grid's own exclusions (deliberate), NOT listing losses — falsifier: any shared hole failing to co-occur with a grid-level exclusion (a run-count difference the configs would name).",
  "expected_verdict": "PASS (mechanism: the maintenance form's fourth clean read + the discriminator legs' full captures persisted + the +536's four-class decomposition EXACT (406+106+12+12) + the 42's two-partition reconciliation EXACT + the number-census's five shared-consensus structures with the consensus lists named per-series; the swap (the r102 three-face register WITHOUT the camel-gate clause) departs 2-of-3 legs with no decomposition — relative gap 0.6667; the headline is NONZERO: one new law-clause named, one residual decomposition closed, one census class opened)"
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
import subprocess
sh = hashlib.sha256(open(P, "rb").read()).hexdigest()[:8]
print("post-row sha:", sh)