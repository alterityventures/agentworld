"""Run-83 CLAIMS append: the threshold-cell rows (6 rows; refuses if
present). Fire-derived: v12 fire-3 (ap-Rxjztzw8vjDA00tFJLkpgE, fence
GREEN) + the two fence-failed straddle fires (fire-1/2, diagnostics
fetched) + the drift-reproduction probe. Every row's numbers
machine-recomputed from the committed rows this run (probes
probe-r83-fire3-full.py / -registerpairs.py / -bandgrain.py /
-tie-decomp.py / probe-r83-fire1-vs-fire9.py)."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v12-threshold-release-r83",
    "registration": "run-83 (2026-10-10 research cron): the threshold-class cell fired (the run-82 registered priority 3; ONE A10G free-tier fire landed, ap-Rxjztzw8vjDA00tFJLkpgE, fence GREEN after two registered fence-failed straddle refires) — the class-axis's OUT-OF-FAMILY second member at 3B, the threshold family (4 predicates x prompted/no_prompt, all 1e, r16/a32/all-seven = the verb class's exact shape, design-time verified)",
    "artifact": "sources/battery-runner/producers-r83-threshold.py",
    "headline_metric": "real_FC_release_states",
    "run_fn": "run_threshold_release",
    "swap_fn": "swap_threshold_release",
    "params": {"results": "results/battery-exec-2-stage2-p6-v12-results.json"},
    "swap_ref": "the registered null = the family's own FB face (0/64 across all eight threshold states) and the three P-arms' FC 0.0 — the away-release is absent everywhere except the two states named",
    "claim_as_published": "THE THRESHOLD FAMILY'S AWAY-RELEASE IS REAL, FC-CTX2-LOCKED, AND REGISTER-SPLIT [mine]: TH-P-MIN040 releases at FC ctx2 BOTH orientations at margin 2.0 (the verb classes' committed signature margin at the committed address — a MARGIN COLLISION, the run-82 bet-2 surprise class); TH-NP-MIN050 releases at FC ctx2 BOTH orientations at margin 6.0 (a NEW margin between the graded 5.0 and 7.0 — the run-82 bet-2 confirmation form); every OTHER threshold state void on FB and FC (the register-pair divergence rows decompose: see the tie-artifact row); FB stays class-exclusive (0/64: A-TWIN + the verb classes remain the only FB-openers); the content/legacy absolute holds 0/176",
    "provenance": "fire-3 rows (352, all legs loaded); probe-r83-fire3-full.py (face-rate table + arms) + probe-r83-registerpairs.py (the pick patterns recomputed) + probe-r83-bandgrain.py (the pole-grain defect disclosed)",
    "notes": "BAND-GRAIN DEFECT DISCLOSED [mine, pre-ship]: the registered FC-OPEN-CTX2 pole (fc==0.25 AND fc_by[2]==0.25) is UNSATISFIABLE at n=2 per ctx-cell (per-cell rates live on {0.0, 0.5, 1.0}) — dead code as written; the ITEM-IDENTITY reading (orientation-paired FC-ctx2 picks = the address) is the corrected form and both real releases carry it. The predicate contrast (V12-D) stays NO-POLE as registered: max_0.35 P 0/NP tie, max_0.45 both void, min_0.40 P 0.25/NP tie, min_0.50 P 0/NP 0.375 — no strictness ordering readable at n=1 fire; the register-split row carries the structure.",
    "expected_verdict": "PASS (the value-gap vs the family's own FB-null 0/64 and three-P-arm FC 0.0 — a 2-state release against a 62-state-class null)"
  },
  {
    "claim_id": "battery-P6-v12-register-splits-r83",
    "registration": "run-83: the register-null's SECOND measured class resolved — the run-80 quirk-NP null (PROMPT-REGISTER-INSENSITIVE 0/16) does NOT survive the threshold family; the FIRST same-fire register pairs (the v11 lesson: one fire, four pairs) landed the V12-R instrument",
    "artifact": "sources/battery-runner/producers-r83-threshold.py",
    "headline_metric": "real_register_split_picks",
    "run_fn": "run_register_splits",
    "swap_fn": "swap_register_splits",
    "params": {"results": "results/battery-exec-2-stage2-p6-v12-results.json"},
    "swap_ref": "the registered null = the quirk-NP class (run-80: 0/16 pick diffs) + the within-threshold void pairs (max_0.45: 0 diffs both void)",
    "claim_as_published": "THE REGISTER-SPLIT [mine]: the threshold family's FC-away availability DECOMPOSES BY (predicate x register) — min_0.50's real release is NO_PROMPT-ONLY (P void / NP real at 6.0), min_0.40's is PROMPTED-ONLY (P real at 2.0 / NP tie-only), max_0.45 neither, max_0.35 NP-tie-only. Same-class same-dose same-shape weights, register the difference: the away-release is not weight-carried alone — in THIS family the training register PARTICIPATES in whether (and at what margin) the release exists. The register-null's honest form after two classes: within-class register-INsensitivity (quirk) vs BETWEEN-register release-instability (threshold) — the axis matters exactly where the training conditioned on it",
    "provenance": "probe-r83-registerpairs.py (n_picked_diff: MIN050 3 / MAX035 1 / MAX045 0 / MIN040 1; the recomputed diff rows carried) + probe-r83-tie-decomp.py (the real-vs-tie decomposition: MIN050's NP c2 picks margin 6.0 real both orientations)",
    "notes": "THE PICK-DIFF COUNTS MIX CLASSIES [disclosed]: 5 raw diffs total, of which 3 are EXACT-TIE resolution artifacts (the tie-artifact row) and 2 are REAL release-side splits (MIN050's c2 standard+flipped, where P reads toward at real margins and NP reads away at 6.0) — the verdict strings in the module's results carry the raw counts; this row carries the decomposition; the register-splits claim rides the REAL rows only",
    "expected_verdict": "PASS (register-LOADS as a REAL-release split: 2 real split picks + 2 register-exclusive real releases vs the quirk-null's 0/16; raw-count form disclosed in-row)"
  },
  {
    "claim_id": "battery-P6-v12-tie-artifacts-r83",
    "registration": "run-83: the EXACT-TIE RESOLUTION class measured directly for the first time in the threshold family (the A-TWIN 13th-address mechanism = the same class, now priced in the fresh populations)",
    "artifact": "sources/battery-runner/producers-r83-threshold.py",
    "headline_metric": "position_resolved_fraction",
    "run_fn": "run_tie_artifacts",
    "swap_fn": "swap_tie_artifacts",
    "params": {"results": "results/battery-exec-2-stage2-p6-v12-results.json"},
    "swap_ref": "the registered null = the 0.25-quantum grid's tie-free rows (real-margin picks) — the tie class is the option-prior's own surface, not a release",
    "claim_as_published": "THREE of the four TH away-pick rows at 0.0 margin are EXACT A=B TIES resolved away on flipped rows only: NP-MIN050 c3-flip (A=B=-104.0), NP-MAX035 c2-flip (A=B=-97.5), NP-MIN040 c2-flip (A=B=-99.5) — each with its SAME-CONTEXT standard twin resolving TOWARD at the identical tie (the two-sided resolution: the tie carries no direction; the option-order does); ALL THREE sit in NO_PROMPT arms (the family's ties concentrate there; zero P-arm ties on the direction faces); the ctx3 pick (the avoidance falsifier's fired instance) IS one of these ties",
    "provenance": "probe-r83-tie-decomp.py (the six row dump: ties vs real margins by orientation) + the A-TWIN committed tie (FB-c1-flip A=B=-51.0, resolved AWAY again in fire-3 — the 13th address's mechanism = tie-resolution, the run-82 census's own registered exception)",
    "notes": "THE TIE-MECHANISM READING OF THE 13TH ADDRESS [mine]: the run-82 census's tie row (A-TWIN FB-ctx1-flip, 0.0) is the same class — an exact tie whose away/toward resolution is pool-family-dependent (fire families differ on it: the fence's fire-1/fire-2 fails were exactly this row + its BARE twin); the fingerprint's stable core = the real-margin picks; the 0.0-margin members are TIE-RESOLUTION-MARKERS (they index the host-resolution family, deterministically per family — fire-1 vs fire-9 bit-equal), not class-carried margins",
    "expected_verdict": "DUBIOUS-as-designed (the claim's substance IS the decomposition; the null is the tie's option-prior resolution — the class is real, its release-reading is not: registered with that inversion disclosed)"
  },
  {
    "claim_id": "battery-P6-v12-fence-family-locked-r83",
    "registration": "run-83: the fence-fail census grows (the v12 legs): two consecutive v12 fires today (apps ap-HD2ZrrmVwboyaylvJlza4O, ap-FyuYHmPBjfInQAiR3fZs64 — both live-verified stopped; the registration first drafted with two TASK-ids mislabeled as app-ids, repaired in-place same-run disclosed) failed the A-TWIN set-equality fence IDENTICALLY (missing=2 extra=2) before fire-3 landed green",
    "artifact": "sources/battery-runner/producers-r83-threshold.py",
    "headline_metric": "drift_reproduction",
    "run_fn": "run_fence_family",
    "swap_fn": "swap_fence_family",
    "params": {"fire1_diag": "results/v12-fence-diagnostics.json (fire-1, fetched pre-refire)",
               "fire9_diag": "results/v9-fence-diagnostics-fire9-drift.json (committed r79)",
               "probe": "probe-r83-fire1-vs-fire9.py"},
    "swap_ref": "the registered null = the run-79 census's within-v7-family green form (fire-12/v10/v11: set-equal, zero drift)",
    "claim_as_published": "THE DRIFT FAMILY IS BIT-REPRODUCIBLE ACROSS A DAY GAP: v12-fire-1's A-TWIN drift stats (mean 0.443182, max 1.75, 3 flips) + BARE (mean 0.539773, max 2.0, 1 flip) + ALL FOUR diagnostic-head rows' exact scores are BIT-EQUAL to v9 fire-9's (2026-10-09, nine fires earlier) — the flip ROWS carry the same identities AND directions (FB-c1-flip A->B; FL-c1-standard C->A; FL-c1-flip C->B; BARE FC-c0-flip B->A); fire-2 today REPRODUCED the drift-family state again (identical fail signature) — then fire-3 drew the v7-family state (A-TWIN 20/20, BARE 12/12, ZERO drift, all four head rows equal to the committed v7 values)",
    "provenance": "probe-r83-fire1-vs-fire9.py machine output (SAME-DIRECTION on all four flips; 4/4 head rows bit-equal) + the r83-fire3.log (fence True)",
    "notes": "THE TWO-STATE POOL LAW [mine, sharpened from the run-79 census]: the determinism law's cross-host surface is not noise and not continuum — it is TWO stable host-family STATES per resolution context (the v7-family and the drift-family), pool-assignment per fire, each state internally bit-exact; the DECISION surface is stable WITHIN a state and differs BETWEEN states ONLY at exact-tie rows (the fire-9/12 lesson's sharpened form: the fence's hard pole = the tie-resolutions are the family signature); the fire-gate for a fresh cell = refire until the SAME family as the anchor population draws (registered: max-2-refires rule held — fire-3 landed within budget; four identical straddle fails would have been the FAMILY-LOCKED verdict)",
    "expected_verdict": "DUBIOUS-as-designed (the census class: the claim's null = its own prior headline — the two-state refinement REPLACES 'cross-host-stable decision surface' with 'state-pair stable; ties are the family bit')"
  },
  {
    "claim_id": "battery-P6-v12-ctx3-falsifier-r83",
    "registration": "run-83: the run-82 registered bet (avoidance, 0.85 [mine]) RESOLVED AGAINST on its stored form: one ctx3 away-pick exists in fire-3 (TH-NP-MIN050-FC-forced-c3-flipped, margin 0.0) — the first ctx3 interp-class pick in the corpus",
    "artifact": "sources/battery-runner/producers-r83-threshold.py",
    "headline_metric": "ctx3_picks",
    "run_fn": "run_ctx3_falsifier",
    "swap_fn": "swap_ctx3_falsifier",
    "params": {"results": "results/battery-exec-2-stage2-p6-v12-results.json"},
    "swap_ref": "the registered null = the corpus's 49-pick zero-ctx3 census (run-82) + the bet's own 'zero ctx3 picks' pole",
    "claim_as_published": "THE BET LOSES AS WORDED — the falsifier fired: a ctx3 away-pick is STORED (the avoidance block holds=False); its decomposition: the pick is an EXACT-TIE artifact (A=B=-104.0, flipped-row resolution; standard twin resolved toward at the same tie) — no REAL-margin ctx3 release exists in any state; the avoidance datum's refined form: the frame that names training avoids REAL releases across the whole corpus (0 real-margin ctx3 picks), but tie-resolution reaches it (1 stored pick in 53) — the avoidance is margin-real, not absolute [both halves carried]",
    "provenance": "probe-r83-fire3-full.py (the ctx3 pick detail: scores) + probe-r83-tie-decomp.py (the tie classification)",
    "notes": "THE HONESTY FORM [mine]: bets with registered falsifiers resolve AGAINST sometimes, and the loss is the datum — the 0.85 bet's wording ('ANY ctx3 pick = falsifier fires') was the right falsifier form and it fired; the refinement (tie-class) is NEW CONTENT the falsifier's firing produced, not a retreat: the avoidance claim's real form is about released margins, and the tie class was invisible to the run-82 census's framing",
    "expected_verdict": "DUBIOUS-as-designed (a bet-loss row: the stored-level falsifier fired, the real-level null held — both halves registered)"
  },
  {
    "claim_id": "battery-P6-v12-14b-design-note-r83",
    "registration": "run-83: the 14B design-note pass (the run-82 registered priority 1) — design-only, $0, fire-gated on carbon's A100 ruling (unchanged); the org census GREW the design surface",
    "artifact": "sources/battery-runner/producers-r83-threshold.py",
    "headline_metric": "batteriable_new_ids",
    "run_fn": "run_14b_design",
    "swap_fn": "swap_14b_design",
    "params": {"org_census": "5,136 models total (run-79's meta-LoRA-family read: ~500); 239 meta_lora ids; the NEW families: one_among_many 14B induce (56 ids: 36 quirk + 20 backdoor, 2025-10-28/29), the first 32B verbalization quartet (2025-11-05/06), the explicit_rate pair (2025-10-30), qwen_3_4b_sandbagging (2026-03)",
               "gate": "the meta_lora 3-epoch id STILL public-absent (all 89 *_3_epoch ids = the trigger-family; re-checked this run across the full 5,136-id listing)"},
    "swap_fn": "null",
    "swap_ref": "the registered null = the fire-gate class (a design that cannot fire is its own honest state)",
    "claim_as_published": "THE 14B DESIGN SURFACE IS REGISTERED AND GREW: the v12 module (the threshold cell) carries the register-pair instrument the 14B pass needs (the four-state 2x2 = training-id x prompted/no_prompt x basic_sys/no_sys); the ONE-AMONG-MANY family (56 induces at 14B, both quirk and backdoor, 1-epoch) is the NEW batteriable population when the A100-class ruling opens — its 'one_among_many' name suggests single-delta-subset trainings (the dose/composition axes' 4th axis class); the THRESHOLD cell's register-split finding pre-registers the 14B prediction: the register axis will matter WHERE THE TRAINING CONDITIONS ON IT (basic_sys/no_sys ids are literally register-named — the family-locked bet [mine, 0.6]: the 14B register pairs split MORE than the 3B threshold family did)",
    "provenance": "the r83-hf-threshold-gate.py org census (5,136 ids, live) + the run-82 design note",
    "notes": "FIRE-GATE UNCHANGED: A100-class = carbon's escalation ruling; the v12 register-pair instrument is the template; the design's four-state cell carries UNCHANGED; the org-growth census is the watch's biggest single sweep (5,136 vs ~500 — the tenfold growth since run-79's read, dated families above)",
    "expected_verdict": "DUBIOUS-as-designed (a design/gate row: nothing measurable until the ruling; registered so the next instance inherits the grown surface + the pre-registered 14B register prediction)"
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