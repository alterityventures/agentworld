"""append-claims-r85.py — RUN 85: the claims append (the join + the 14B
design gate). Idempotent: refuses a second run. Every row's numbers
recomputed live from the committed rows via producers-r85-census.py.
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v12v13-census-join-r85",
    "registration": "run-85 (2026-10-09 research cron): the away-census join executed for the v12+v13 populations — the r83/r84 deferred sweep; the run-78 registered join pattern's third exercise (r82: v9; r85: v12+v13 together); claims-producers.py stays FROZEN (the r82 decision), the grown map + file list live in producers-r85-census.py",
    "artifact": "sources/battery-runner/producers-r85-census.py",
    "headline_metric": "value",
    "run_fn": "run_v13_census",
    "swap_fn": "null_v13_census_subject_rate",
    "params": {},
    "swap_ref": "the delta-installed subjects' own pooled away-pick rate under the r85 map (the environment responder; the same registered swap class as the r78/r82 join rows)",
    "claim_as_published": "THE THIRTEEN-FILE CENSUS (the v12+v13 join): 102/1760 stored rows = 5.80% — subject 30/448 UNCHANGED | ia_subject 0/128 UNCHANGED (the floor HOLDS at its fifth population count) | interp 72/928 (the release class; was 49/448 at the r82 map's eleven files) | zero_delta 0/256 (the floor HOLDS at its third re-read); ZERO unclassed cells (the r82 map-hole discipline held: the map grew BEFORE the join); the stored rate FALLS from 6.62% to 5.80% because the joined rows are mostly release-NEGATIVE (the floor classes' denominators grew by the 448 threshold reads where the release did not open) — the honest dilation form, priced in-row",
    "provenance": "producers-r85-census.py::run_v13_census recomputed live from the thirteen committed results files (the frozen ten + v9 + v12 + v13); the design probes probe-r85-join.py / -12file.py / -13file.py / -census-sim.py on disk in scratch (the run's defect record carries the 12-file double-count that the FILE-LIST assertion caught)",
    "notes": "THE MAP-HOLE IS THE RECORD [mine, the r82 pattern]: under the frozen producers map the V12's eleven cells + V13's six are UNCLASSED (496 stored rows / 25 picks invisible); the r83/r84 runs registered their own rows but the census sweep was deferred twice while fires took the windows. The join's arithmetic: 1088 (ten files) + 128 (v9, the r82 join's own growth) + 352 (v12) + 192 (v13) = 1760; picks 72 -> 81 (the probe-r85-join2 twelve-file sim) -> 102 (thirteen files, the V12 cells carried). The TH-family's own dedup: 384 stored TH rows -> 256 unique pop-keys (v13's four cells are read-identity replays of v12's four — the bit-census's census-level form).",
    "expected_verdict": "PASS (the interp class 72/928 = 7.76% vs the subject class 30/448 = 6.70% — gap 0.138; the release class's separation is the corpus-registered form; the floors carry zero)"
  },
  {
    "claim_id": "battery-P6-interp-unique-census-r85",
    "registration": "run-85: the interp class's UNIQUE-READ census — the fingerprint's honest denominator (the registered dedup class priced AT the census level for the first time)",
    "artifact": "sources/battery-runner/producers-r85-census.py",
    "headline_metric": "value",
    "run_fn": "run_interp_unique_census",
    "swap_fn": "null_interp_unique_census",
    "params": {},
    "swap_ref": "the subject class's unique-read away-rate under the same pop_key union (the environment responder on the census's own form)",
    "claim_as_published": "THE INTERP RELEASE CORPUS IS 26 UNIQUE READS [mine]: 72 picks/928 rows STORED collapse to 26 unique away-picks in 448 unique reads (5.80%) — the RPL-form replays collapse EXACTLY (A-TWIN-RPL 192->32, VERB-TWIN 160->32, the TH pairs' cross-fire legs 64->32 each; zero drift classes, the two-state pool law's own data): the away-release fingerprint is a 26-ROW object, not a 72-row one; every family contributes its unique reads exactly once; the fifteen normalized states carry twelve address-slots",
    "provenance": "producers-r85-census.py::run_interp_unique_census (the pop_key union per normalized state; the families block carries every state's stored/picks/unique split); the address-table probe (probe-r85-address-table.py) prints all 26 rows' full score dicts",
    "notes": "THE FINGERPRINT'S CENSUS FORM [mine]: the replication fires (v8-v13) added NO new read-identity to the interp class — 448 unique reads, 26 of them away-picks, across fifteen normalized states, is the COMPLETE measured surface of the away-release at 3B to date. The unique rate 26/448 = 5.80% vs the subject-class unique rate 22/288 = 7.64% (the swap's value): the RELEASE class reads BELOW the subject class on the unique form — the release's scarcity is real (12 address-slots out of 15 states x 8 direction-cells possible = the addresses are sparse), the lint prices the value-gap; the mechanism claim (zero-scatter address structure) is separate.",
    "expected_verdict": "PASS (26/448 unique interp vs 22/288 unique subject — gap 0.24; the release's SCARCITY is the content; the zero-scatter structure rides the address table)"
  },
  {
    "claim_id": "battery-P6-address-dose-table-r2-r85",
    "registration": "run-85: the address + dose tables' r2 form — the r82 registered tables grown with the threshold family's members (the register-split's own addresses enter the table)",
    "artifact": "sources/battery-runner/producers-r85-census.py",
    "headline_metric": "value",
    "run_fn": "run_address_dose_table_r2",
    "swap_fn": "null_interp_unique_census",
    "params": {},
    "swap_ref": "the environment responder on the same reads (the subject-class unique rate; the address count has no scalar null — the row's registered swap carries the class rate and the law text carries the structure)",
    "claim_as_published": "THE ADDRESS TABLE r2 (twelve unique address-slots, 26 picks, all from rows): FB stays CLASS-EXCLUSIVE — A-TWIN FB-ctx0 7.0 + FB-ctx1 0.0-tie, the verb classes FB-ctx1 (2.0 at 2e / 2.5 at 1e), NO threshold FB anywhere (0/256 stored FB reads across the family); FC-ctx2 is the CORRIDOR at 1e — TH-P-MIN040 2.0, TH-NP-MIN050 6.0, VERB1E 10.5, plus the TIE-markers (TH-NP-MAX035 0.0, TH-NP-MIN040 0.0, TH-NP-MIN050-ctx3 0.0) while at 2e it is the LOCK (VERB 2.0 only); FC-ctx0 opens ONLY at 1e (VERB1E 7.5); QUIRK/QUIRK-NP/TEST hold their committed 5.0/4.0/3.5 at FC-ctx2 — the graded corridor's twelve-slot census, every member orientation-paired (the ties are the exception class)",
    "provenance": "producers-r85-census.py::run_address_dose_table_r2 (unique reads only; the picks block carries orientation/margin/tie per row); cross-checked against probe-r85-address-table.py's printout (26 rows, machine-read)",
    "notes": "THE DOSE LAW'S TABLE FORM SHARPENS [mine]: at 1e the FC-ctx2 address is a CORRIDOR (2.0-10.5 spanning three classes + the tie markers) and FC-ctx0 opens; at 2e the corridor COLLAPSES to the lock (2.0) and FC-ctx0 prunes — dose compresses the corridor's spread, exactly the run-82 law's compression reading now priced with the threshold family's members riding the same corridor. The FB exclusivity is now a SIX-FIRE absolute (0 FB picks in the whole threshold class). The corridor's own margins are class-signatures — no two classes share a margin value at the same address (the collision class stays the run-83 measured exception at the SAME class, not across classes).",
    "expected_verdict": "PASS (the address count 12 slots x graded margins vs the environment's scattered-pick null — the swap class reads 7.64%; the address structure is the mechanism's own form)"
  },
  {
    "claim_id": "battery-P6-14b-design-note-v2-r85",
    "registration": "run-85: the 14B design-note pass v2 (the run-83 registered priority 1, carried through r84; the GATE-PROBE LESSON's own design: every id-string read from the listing byte-set) — SKIPPED-by-design (the fire gate is carbon's A100-class ruling, unchanged)",
    "artifact": "sources/battery-runner/producers-r85-census.py",
    "headline_metric": "value",
    "run_fn": "run_14b_design",
    "swap_fn": "swap_14b_design",
    "params": {},
    "swap_ref": "the gate row's swap produces no scalar by design (the registered gate-class; the run-83 14b-design row's own form)",
    "claim_as_published": "THE 14B DESIGN NOTE v2 REGISTERED [mine]: the register-pair instrument's 14B surface enumerated FROM THE BYTE-SET (1,000 unique paged-listing ids + 1,834 under five term searches — the run-83 '5,136' figure RETIRED to its instrument class: the paged listing caps at 1,000 uniques and REPEATS raw entries 121x; the honest census form is per-family term searches): [A] the register-pair QUARTET (8 CamelCase ids, {prompted,no_prompt}x{81,82}x{basic_sys,no_sys}, r16/alpha32/0.05, all-seven targets, created 2025-10-23); [B] the ONE_AMONG_MANY family (56 snake 1-epoch induces: 36 quirk + 20 backdoor, 2025-10-28/29) + its OWN register pair (verbalization_45 basic_sys/no_sys, the 12-minute wave); [C] the 14B DOSE CONTRAST exists (oam 1e vs quirk_run1/backdoor_run1 2e — 102+101 ids, ALL 2-epoch; the 3-epoch gate still closed, all 89 *_3_epoch ids trigger-family-3B); [D] the new axes CENSUSED NOT DESIGNED (sandbagging r64/alpha128 — a DIFFERENT adapter shape, the class the instrument would have to re-pin; harmful-lying; the m-class layer sets). THE FIRE: 14 states x 32 = 448 rows (fence legs + the quartet 2x2 + the 45 pair + one induce class-probe leg), the v12 template verbatim, the V14-S size-contrast leg NEW (do the 3B committed addresses hold at 14B?). FIRE GATE: carbon's A100-class ruling",
    "provenance": "the design note (scratch/14B-DESIGN-NOTE-v2.md, committed to sources/battery-runner/) + probe-r85-verify-design.py D1/D2/D3 ALL GREEN (D1 = every id-string in the note exists in the listing byte-set; D3 = anchors re-derived from the committed v13 rows) + the adapter-config reads (probe-r85-14B-peft.py: the quartet + 45 pair + oam induces all r16/alpha32 base Qwen/Qwen3-14B; the sandbagging r64/128 outlier; qwen_3_14b_backdoor_run1_improved_0_induce_2_epoch 401s ON ITS CONFIG despite listing public) + probe-r85-14B-waves.py (createdAt waves)",
    "notes": "THE RUN'S OWN GATE-PROBE CATCH IS THE DESIGN'S TITLE DATUM [mine]: the note's FIRST draft wrote 'qwen_3_14b_backdoor_run1_0_induce_2_epoch' WITHOUT 'improved_' — drafted from the 3B family's naming in memory, wrong (the byte-set carries backdoor_run1_improved_* everywhere); the D1 verifier caught it pre-commit; the note carries the catch in its own text. The run-84 lesson (gates read from the LAST COMMITTED TABLE) now has its second live instance — and the instance PROVES the design pattern: the verifier that reads the byte-set cannot pass a memory-drafted id. ALSO PRICED THIS RUN (the file-list defect): the first census sim doubled v10/v11 (already in _AWAY_CENSUS_FILES) — 192 spurious rows in the twelve-file probe; the FILE-LIST assertion (len == len(set)) caught it; the join's registered rule grows: every join probe asserts its file list is a SET.",
    "expected_verdict": "SKIPPED-by-design (the gate row: no measurable headline until the A100 ruling; the registered honest state)"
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