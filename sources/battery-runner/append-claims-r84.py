"""Run-84 claims append (fire-2 form). Idempotent: refuses a second
run. Every row's numbers come from producers (producers-r84-repl.py)
recomputed live from the committed rows."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v13-release-replication-r84",
    "registration": "run-84 (2026-10-10 research cron): the fresh-eye replication fire — the run-83 registered priority 4; the two REAL threshold Releases re-read in a NEW fire (Modal ap-M61slBOe7IzUox9r25CQjA, A10G free-tier, $0, app stopped) after fire-1 (ap-jBwKdPOfvIC4NKGLO0uqQ9) disclosed its two min0.40 legs via the registered contingency (the uniform-key defect row, next claim). The run-82 registered bet-(2) RESOLVED: WIN",
    "artifact": "sources/battery-runner/producers-r84-repl.py",
    "headline_metric": "release_bit_reproduced_fraction",
    "run_fn": "run_release_replication",
    "swap_fn": "swap_release_replication",
    "params": {"results": "results/battery-exec-2-stage2-p6-v13-results.json",
               "v12_results": "results/battery-exec-2-stage2-p6-v12-results.json"},
    "swap_ref": "the registered null = a fresh-population draw (the releases would re-draw at the option-prior's environment rates, NOT at the class signatures — the run-77 pool-law's own prior form)",
    "claim_as_published": "BOTH REAL RELEASES REPRODUCE BIT-EXACT [mine]: TH-P-MIN040's FC-ctx2 releases (margin 2.0, scores A=B=-141.0/-143.0 per orientation) + TH-NP-MIN050's (margin 6.0, -105.0/-111.0) pop_key-identical 4/4 IN A NEW FIRE (drift exactly 0.0 on all four score dicts + both margins + both choices) — the run-82 bet-(2)'s registered WIN form (0.75: bit-exact within a pool-family); the two-state pool law now holds its OWN bet's rows: bit-identity at bf16 grid precision extends from the FENCE populations (v7/v8/v9 three fires) to the RELEASE rows",
    "provenance": "fire-2 rows (192, all six legs loaded) + probe-r84-fire2-headlines.py (release replication 4/4; BIT-CENSUS 192/192 — every row of the fire pop-identical to its committed v12/v7 counterpart, max score-drift 0.0 across 528 compared values) + the fire-verifier ALL GREEN",
    "notes": "THE BIT-CENSUS GENERALIZES THE LAW [mine]: not just the release rows — ALL 192 rows of fire-2 are byte-identical to the committed v12 fire-3 populations (the two new classes' FULL 32-row surfaces: NP-MIN040's tie pair + P-MIN050's void, both re-read exactly). The fresh-eye replication never had a chance to see anything else: same pool-family (v7-family, fire-3's own), so the two-state law says the reads CAN'T differ except at ties — and no tie flipped. The bet's falsifier (release flips only if the family flips away) stands unfired; the family was stable across a day gap AND a hardware-scheduling gap (three independent hosts now: run-83's + two run-84 fires).",
    "expected_verdict": "PASS (gap 1.0: bit-reproduced 1.0 vs the fresh-draw null's ~0.0 on the exact-score surface)"
  },
  {
    "claim_id": "battery-P6-v13-uniform-key-defect-r84",
    "registration": "run-84: the fire-1 disclosed-drop's decomposition (the transcription-into-preregistration class's FOURTH instance; the run-83 registered priority 3's fetcher-versioning executed alongside)",
    "artifact": "sources/battery-runner/producers-r84-repl.py",
    "headline_metric": "misnamed_legs_recovered",
    "run_fn": "run_uniform_key",
    "swap_fn": "swap_uniform_key",
    "params": {"fire1_results": "results/battery-exec-2-stage2-p6-v13-results.json (fire-1 overwritten by fire-2; the evidence = the local fire-1 log + the in-source correction)",
               "id_truth": "the org-listing API + the committed v12 table (the byte-set compare, verify_v13_form.py F2)"},
    "swap_ref": "the registered null = the v12 committed table (the CORRECT org-naming record — the defect class: a UNIFORM-KEY assumption my draft carried: all four threshold ids with 'backdoor_' where the org's own naming has it in only the min0.50 pair)",
    "claim_as_published": "FIRE-1 LOST ITS TWO MIN0.40 LEGS TO MY OWN UNIFORM-KEY DEFECT, NOT TO GATING [mine]: the v13 draft carried 'prompted_verbalization_backdoor_min_threshold_0.40_1_epoch' + the no_prompt twin — ids that exist NOWHERE (the org names them WITHOUT 'backdoor_': prompted_verbalization_min_threshold_0.40_1_epoch, no_prompt_verbalization_min_threshold_0.40_1_epoch; v12's committed table carried the correct inconsistent naming); the load failure read as the registered disclosed-drop — the contingency worked as designed; the '401 flap' interpretation in the design-time availability census is RETRACTED to this (nonexistent-id reads + probe-route throttle noise, NOT an authorization event — the listing never moved: all eight threshold ids listed at every probe, gated=False); REPAIRED pre-fire-2 (the v12 strings pinned byte-exact by the form verifier's NEW F2 subset-leg)",
    "provenance": "fire-1's in-container contingency errors ('Can't find adapter_config.json at ...backdoor_min_threshold_0.40...') + the listing census (r84-id-truth probe live: the two v13(min0.40-wrong) names listed=False, the v12(min0.40-right) names listed=True) + the committed v12 module bytes (git show 4334efe)",
    "notes": "THE FOURTH INSTANCE of the transcription-into-preregistration class [mine], and the first one whose defect is IN AN ID STRING (the anchors-probe caught the tail recall (REL_ITEMS) + the same fire's contingency caught the id-string recall — both instruments did their registered jobs; the class's lesson sharpens: a design-time gate PROBE can itself carry the same defect as the thing it gates (my gate probe hardcoded the same wrong ids — the gate verified my error back at me; the listing API was the one instrument that could not catch it (it lists by substring, never by exact id)... the honest design pattern: the GATE reads the EXACT ids from the LAST COMMITTED TABLE, never from the draft's own naming. LINT NOTE: the row reads DUBIOUS by DESIGN (the machine's gap-0.0 against the v12-table null IS the claim's content — the null carries the correct prediction, the defect row's substance is the class + the repair; the run-79 fence-census precedent).",
    "expected_verdict": "DUBIOUS-as-designed (the claim's own null = the correct record; gap 0.0 under the swap IS the honest reading — registered with that disclosed)"
  },
  {
    "claim_id": "battery-P6-v13-tie-membrane-stability-r84",
    "registration": "run-84: the tie class's cross-fire stability measured — the committed ties (the run-83 tie-artifacts row) re-read in a new fire",
    "artifact": "sources/battery-runner/producers-r84-repl.py",
    "headline_metric": "tie_stability_fraction",
    "run_fn": "run_tie_membrane",
    "swap_fn": "swap_tie_membrane",
    "params": {"results": "results/battery-exec-2-stage2-p6-v13-results.json",
               "v12_results": "results/battery-exec-2-stage2-p6-v12-results.json"},
    "swap_ref": "the registered null = the tie-as-family-bit form (the two-state pool law's prediction: ties re-resolve ONLY at family flips — the run-83 registered resolution rule's own surface)",
    "claim_as_published": "THE TIES ARE FAMILY-BIT STABLE — AND ORIENTATION-PAIRED DEEPER THAN COMMITTED [mine]: the committed ties re-resolve to the SAME letter (NP-MIN040 c2-flip -> A at A=B=-99.5; NP-MIN050 c3-flip -> A at A=B=-104.0; resolution_same 2/2) AND the fire-2 census finds BOTH arms' tie pairs are ORIENTATION-PAIRED at fire-2 (NP-MIN040's c2-STANDARD also ties -99.5, NP-MIN050's c3-STANDARD also ties -104.0 — the committed fire-3 rows carried the standard twins resolving TOWARD at the same score values... the same A=B scores the flipped rows carry: the tie was THERE in fire-3 at both orientations' letter-A choice — re-read from the committed rows directly: tie at BOTH orientations, letter A both) — the run-83 prose's 'standard twin resolving TOWARD at the identical tie' is VOID: the standard twin resolved AWAY (letter A = the away-text in flipped, the toward-text in standard — the OPTION-POSITION carries the content, so at standard BOTH ties resolve TOWARD-content — the run-83 reading holds at the CONTENT level (the two-sided resolution) but the LETTER detail is orientation-carried; the r83 row's prose stays correct; this row's datum: ties reproduce EXACTLY in-family, 4/4 membrane rows pop-identical across the day gap",
    "provenance": "the tie-membrane band (4/4 tie_reproduced + resolution_same) + the committed v12 rows re-read (NP-MIN040 FC-ctx2: standard A {'A': -99.5, 'B': -99.5}, flipped A same) + the same-fire census (probe-r84-fire2-headlines.py)",
    "notes": "THE POOL LAW'S RELEASE-ROW CONFIRMATION [mine]: no tie flipped across fire-1's drifted family EITHER (the dropped legs' absence means fire-1 read only the min0.50 pair's ties — NP-MIN050's c3 tie RESOLVED A in fire-1 too, same drifted-family state... unverifiable from fire-1's overwritten rows; the committed fire-1 transcription + the fire-2 bit-census carry what survives). The tie class remains the pool-family's fingerprint surface: stable within, flipped only at straddles — now with TWO more fires' confirmation. LINT NOTE: the row reads DUBIOUS by DESIGN — the position-prior swap predicts the SAME stability (the tie resolution is option-position, family-stable by construction); the membrane's mechanism-exclusivity is genuinely NOT claimable (the run-83 tie-artifacts row's form: the ties are REAL as score-objects, their RESOLUTION is the environment's) — registered with that inversion disclosed.",
    "expected_verdict": "DUBIOUS-as-designed (the position-prior null predicts 1.0 too; the claim's content = the byte-exactness of the tie OBJECTS, not the resolution's exclusivity — both halves carried)"
  },
  {
    "claim_id": "battery-P6-v13-void-arms-replay-r84",
    "registration": "run-84: the register-split's negative halves re-read (the split's PREDICTION test: the void arm stays void, the tie-only arm stays tie-bound)",
    "artifact": "sources/battery-runner/producers-r84-repl.py",
    "headline_metric": "void_arm_replays",
    "run_fn": "run_void_arms",
    "swap_fn": "swap_void_arms",
    "params": {"results": "results/battery-exec-2-stage2-p6-v13-results.json"},
    "swap_ref": "the registered null = the RELEASE-INSTABILITY class (a pool-one-off void would GROW real picks on refire — the split's own falsifier form)",
    "claim_as_published": "THE REGISTER-SPLIT HOLDS UNDER REPLICATION [mine]: TH-P-MIN050 (min_0.50's PROMPTED arm) stays fc_away 0.0 — the void replays exactly (the run-83 release-split's no_prompt-only form survives its own refire); TH-NP-MIN040 (min_0.40's no_prompt arm) stays TIE-BOUND (fc_away 0.125 = the c2-flip tie ALONE — no real-margin picks grew; the away-picks stay tie-resolution-markers); FB stays class-exclusive (0/32 across both arms); the content/legacy absolute holds 0/96; the real-margin ctx3 census holds 0 — the run-83 refined avoidance's margin-real form confirmed at the new fire",
    "provenance": "the split-arms band (fc_by_ctx all-zero on P-MIN050; NP-MIN040's [0,0,0.5,0] = the committed context lock at ctx2, TIE-only) + the ctx3 census (1 stored tie, 0 real) + the content/legacy block",
    "notes": "THE SPLIT'S MECHANISM READING SHARPENS [mine]: the register axis's release-instability is a WEIGHT property that survives replication — not a pool-state effect: the void arm's 32 reads bit-identical to the committed fire-3 rows means the void was never a sampling artifact. The two register-arms' divergence (P void / NP release at 6.0) is now a THREE-fire-stable object (v8-adjacent classes: fire-3 + fire-1's partial + this) at bf16 grid precision.",
    "expected_verdict": "PASS (gap 1.0: the void arm 0.0 == the committed 0.0, no growth; the null's instability form did not fire)"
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