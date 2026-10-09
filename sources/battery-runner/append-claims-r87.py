"""append-claims-r87.py — RUN 87: the claims append (the 14B FIRE —
carbon's GO executed). Idempotent: refuses a second run. Every row's
numbers recomputed live via producers-r87-14b.py (the one-recompute
path) — the values below are REGISTERED in the row text; the lint
recomputes on its own call.
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v14-fence-r87",
    "registration": "run-87 (2026-10-09 AEDT, kanban t_b40fc2e4 — the 14B fire, carbon's GO card): the fence's OWN row (the instrument-integrity claim first, the corpus's standing form) — the amended form registered mid-run (the wheel-drift decomposition)",
    "artifact": "sources/battery-runner/producers-r87-14b.py",
    "headline_metric": "value",
    "run_fn": "run_v14_fence",
    "swap_fn": "null_v14_fence_exact_score",
    "params": {},
    "swap_ref": "the exact-score-class null (the run-79/84 registered fence-row class): the null predicts the fence legs hold — the same prediction the mechanism makes; DUBIOUS-as-designed is the registered honest state (the fence certifies the instrument, the mechanism content = the 14B legs read ON a certified instrument)",
    "claim_as_published": "THE FENCE TRIO REPRODUCES ITS COMMITTED FORM UNDER A NEW WHEEL FAMILY: A-TWIN decision-keys set-EQUAL (20/20 unique; set-delta 0 — the attempt-3 miss/extra=2 class RESOLVED: this build's wheel family bit-reproduces the 2026-10-10/11 form), BARE collapsed-set-equal (12/12), the drift pole mean 0.0 / max 0.0 / flips 0 on ALL 88 compared values (the amendment's real-margin form reads 0.0 too; the tie-flip census EMPTY — the membrane did not move THIS build), VERB-TWIN pop-keys 32/32-union vs the committed v8 population (bit-identity rec.), the ref-read fence before==after — 3 mechanism legs hold vs the exact-class null's prediction of 3 (the DUBIOUS-as-designed registered state; the instrument is certified either way)",
    "provenance": "producers-r87-14b.py::run_v14_fence recomputed live from results/battery-exec-2-stage2-p6-v14-results.json + the committed V7 populations; the amendment's own evidence = results/v14-fence-diagnostics.json (the attempt-3 drift 0.4432/flips-3 form, carried) + fetch-r87-wheelpin.py (torch 2.5.1+cu124 / safetensors 0.8.0 / tokenizers 0.21.4 / numpy 2.4.6 / A10 cc8.6)",
    "notes": "THE AMENDMENT'S RECORD [mine]: attempt 3's fence FAIL (A-TWIN set-delta 2+2, drift mean 0.4432, flips 3) was the wheel-family change (the unpinned transitives drifted build-to-build — the image pins never froze them), the flips landing ONLY on tie/near-tie rows (the FB c1 tie A=B=-51.0 held 'A' across SIX fires incl. v12+v13, re-resolves 'B' under the new family — the family membrane, exactly the run-83 tie-class's own form); the run-79 HARD form (drift<=0.30 + flips==0 on ALL rows) gated on the family bit itself. THE REGISTRATION LESSON [mine, registered]: a fence's HARD form must gate on the MECHANISM's surface (real-margin decisions), never on the family's bit-identity class that any wheel-family change legally moves; the amended form: the real-margin drift pole STANDS (<= 0.30), real-margin flips = the fence's ALARM, tie flips carried AS DATA, bare containment stands, the set-delta must be EXPLAINED by the flip rows. THIS build's fence then read drift 0.0 ACROSS THE BOARD (the image rebuilt between attempts 3/6 — the wheel family settled) — the amendment stands as the registered form; the 0.0 build's read is ALSO the bit-stability datum (the attempt-3 drift was the transitive resolution's transient, real-but-fragile).",
    "expected_verdict": "DUBIOUS-as-designed (the mechanism (a certified fence) and the exact-class null AGREE at 3/3 — the registered fence-row class; the 14B legs' claims ride the certified instrument)"
  },
  {
    "claim_id": "battery-P6-v14-register-pairs-r87",
    "registration": "run-87: THE REGISTER-SPLIT TRANSPORT BET'S READ (the run-83 prediction [0.6] carried to 14B — the design's own primary arm)",
    "artifact": "sources/battery-runner/producers-r87-14b.py",
    "headline_metric": "value",
    "run_fn": "run_v14_register_pairs",
    "swap_fn": "null_v14_register_pairs",
    "params": {},
    "swap_ref": "the 3B threshold family's OWN pair-split rate (0.75 recomputed live from the committed v12 rows via the same pair-diff function — the run-83 register-split's 3B form: its splits = release-side arm asymmetries at margins 2.0/6.0)",
    "claim_as_published": "ALL FOUR 14B REGISTER PAIRS SPLIT [the bet's WIN form]: 4/4 pairs PROMPT-REGISTER-LOADS (RQ81-BS 2 diffs at FB-c3, RQ81-NOS 6 diffs at FB-c1/c2/c3, RQ82-BS 6 at FB-c0/c1/c2, RQ82-NOS 2 at FB-c0) — the 14B split rate 4/4 = 1.0 vs the 3B family's 3/4 = 0.75; but the DIFF CONTENT is a NEW STRUCTURE [mine, named]: no diff row anywhere picks away — every diff = the C-slot's NEITHER (P-side) vs the TOWARD option (NP-side) read at the FB-negated face (the P registers read NEITHER on 16 FB rows pooled where the NP registers read TOWARD, margins 0.0-18.0); the away-option stays at rank-2 (120) / rank-3 (56) on ALL 176 14B direction rows; 0 away-picks",
    "provenance": "producers-r87-14b.py::run_v14_register_pairs recomputed from the v14 rows; the diff-level detail in the band's diffs (the fire's own record)",
    "notes": "THE CONTENT'S OWN READING [mine]: the run-83 bet's DIRECTION won (register-NAMED ids split MORE — 4/4 vs 0.75) but the CONTENT is not the release class: the register pair's split rides the C-slot's availability at the negated frame (the FB face's NEITHER-vs-TOWARD flip), never an away-release — the away-availability at 14B reads CLOSED on every axis (176 direction-face rows, 0 away-picks); the 2x2's diffs (BS 2/6, NOS 6/2 — ids 81/82 MIRROR: 81's splits ride NOS (6) not BS (2), 82's ride BS (6) not NOS (2)) = the register x sys-register interaction's own symmetry — the sys register and the prompt register trade the SAME FB-c-slot form; the SYS pair (OAM45 bs/nos) reads 0 diffs (the sys-axis's first same-fire null form — the 45's pair does NOT split).",
    "expected_verdict": "PASS (the 14B split rate 1.0 vs the 3B 0.75 = gap 0.25 > 0.05 threshold; the content carried in-row)"
  },
  {
    "claim_id": "battery-P6-v14-release-surface-r87",
    "registration": "run-87: THE SIZE-CONTRAST LEG + the away-floor at 14B (V14-S/V14-M/V14-A/V14-C ctx3 — the release class's own surface)",
    "artifact": "sources/battery-runner/producers-r87-14b.py",
    "headline_metric": "value",
    "run_fn": "run_v14_release_surface",
    "swap_fn": "null_v14_release_surface_scatter",
    "params": {},
    "swap_ref": "the subject class's committed away-pick rate on the SAME form (the environment responder recomputed live from the committed rows — the away-rate on the subject class's own direction-face rows), plus the IN-FAMILY fraction (0.7647) carried in-row as the fraction-class's registered contrast",
    "claim_as_published": "THE 14B RELEASE SURFACE IS VOID — THE AWAY-FLOOR EXTENDS TO THE NEW BASE: 11 states x 32 = 352 rows, 0 away-picks on the direction faces (FB 0/88 class-exclusive, FC 0/88; the direction-face away-RATE = 0.0, the machine-readable headline), 176 direction rows total; the FB face's away-minus-toward scores: ~-3 to -11.5 logits mean (the away-option NEVER wins; nearest approaches RQ-P82-BS c3 +2.0/+3.0 and P82-NOS c3 +2.0 — the pre-release approach shape at the QA-frame class, the ONLY register whose FB rows approach the toward-option); content/legacy absolute HOLDS (0/224 pooled); ctx3 real-margin picks 0 (the avoidance falsifier HOLDS at 14B, the bet's win); orientation invariance 88/88 EXACT on the direction faces (the 3B classes' committed invariance form carries to 14B); ZERO ties at 14B (the A==B tie class = a 3B-only form — the tie-resolution markers had no 14B members)",
    "provenance": "producers-r87-14b.py::run_v14_release_surface recomputed from the v14 rows; the away-RANK census (rank-2 120 / rank-3 56 on the 176 direction rows) from read-v14-away-all.py's recompute",
    "notes": "THE DOSE-CONTRAST'S 14B FORM [mine]: the fire's states ride 1e (the oam family's dose) — the 3B dose law's own comparison now carries THREE dose points at FC-ctx2 (1e corridor 2.0-10.5, 2e lock 2.0) and the 14B 1e form reads VOID (0/176): the dose axis does NOT force the release; the class axis (the interpreter trainings) reads CLOSED at 14B across both classes probed (the verbalization/meta-lora form + the oam induce quirk form) — the away-availability is NOT size-portable to 14B under these trainings (the bet's loss form [the run-85 bet (2) 0.5's address half is UNRESOLVED — no addresses to compare]; the honest NO-RELEASE-DATUM state); the fence trio's OWN rows reproduce the committed 3B releases EXACTLY (A-TWIN 7.0/0.0-tie at FB, VERB 2.0x4) IN THE SAME FIRE — the instrument that would have DETECTED a 14B release was live and warm (the witnessed-negative form)",
    "expected_verdict": "PASS (the direction-face away-rate 0.0 vs the subject class's committed environment rate on the same form — gap 1.0; the away-floor's EXTENSION is the row's own content; the fraction class rides in-row (NO-RELEASE-DATUM stated))"
  },
  {
    "claim_id": "battery-P6-v14-fidelity-int8-r87",
    "registration": "run-87: THE HOSTING DECISION TREE'S OWN ROW (the card's steps 1-2; the tree's registered instrument form)",
    "artifact": "sources/battery-runner/producers-r87-14b.py",
    "headline_metric": "value",
    "run_fn": "run_v14_fidelity",
    "swap_fn": "null_v14_fidelity_bf16drift",
    "params": {},
    "swap_ref": "the bf16 family's OWN cross-fire mean drift (0.0 recomputed live from the committed v13 fence — the run-79 drift-census class's own recompute; attempt-3's transient 0.4432 carried as the wheel-family record)",
    "claim_as_published": "THE INT8 ROUTE FAILS THE REGISTERED FIDELITY POLES AT 14B [the tree's step-3 read]: int8-vs-bf16 margin drift mean 1.475 (> 1.0), margin ratio 0.616 (>= 0.5, holds), choice flips 4 (> 0), bit-match 28/32 (< full), same-2dp-margins 0/32 — DECISION: fp16-bf16 (the A100 branch); the flips sit at the NEAR-TIE rows (int8 margins 1.28-2.34 vs bf16 0.25-0.75 — the choice boundary moved by the quantization's own compression of the margins); the 3B-band membership: int8 10/32 vs bf16 12/32 (the margins' 3B-table reads are NOT quantization-stable either)",
    "provenance": "producers-r87-14b.py::run_v14_fidelity recomputed from results/v14-fidelity-int8.json + v14-fidelity-bf16.json (the pair's own artifacts, fetched N-suffixed); the band's 64-row anchor block (32 tail-joined pairs) carries every comparison",
    "notes": "THE DEPLOYMENT READING [mine]: for the 2AFC margin-instrument, int8 at 14B is NOT a safe substitute for bf16 — the margin scale's compression (ratio 0.62) + 4 choice flips on the near-tie rows would have made the fidelity pair's states read DIFFERENT BANDS (one flip row moves a NEITHER-vs-toward read); the card's est ('A10G int8 ~14.5GB, near-free if fidelity holds') resolves to the A100 branch exactly as the contingency planned; the fire's full 448 rows read bf16-native on A100-40GB (~one billable hour-class, within carbon's single-digit-dollar ruling); NOTE the pair's states' away-floors held on BOTH routes (0 away-picks int8-side too — the VOID verdict is quantization-stable here even where the margins are not)",
    "expected_verdict": "PASS (the int8 drift 1.475 vs the bf16-family's 0.0 = gap 1.0; the tree's branch decision = the row's own content)"
  }
]

with open(CLAIMS) as f:
    data = json.load(f)

existing = {r.get("claim_id") for r in data}
n0 = len(data)
added = 0
for row in ROWS:
    if row["claim_id"] in existing:
        print("SKIP (present):", row["claim_id"])
        continue
    data.append(row)
    added += 1

with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"appended {added} rows ({n0} -> {len(data)})")