import json, hashlib, os

# The registered pure-append form (runs 114/115/116): snapshot the pre-row
# file byte-preserved (scratch), append exactly one row, verify (json
# parses, 97 -> 98, sha chain, prefix-identity). r117's row.
P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
SCRATCH = '/Users/curtisfox/.hermes/cache/scratch/r117-claims-prerow.json'
SHAS_OUT = '/Users/curtisfox/.hermes/cache/scratch/r117-shas.json'

with open(P, 'rb') as f:
    pre_bytes = f.read()
with open(SCRATCH, 'wb') as f:
    f.write(pre_bytes)
pre_sha = hashlib.sha256(pre_bytes).hexdigest()

pre = json.loads(pre_bytes)
assert len(pre) == 97, len(pre)
assert pre[-1]['claim_id'] == 'battery-P6-r116-dingeto-release-probe-sweep19'
assert pre[-1]['sha_prev'] == '81f0e2e3f4030c37'

row = {
  "claim_id": "battery-P6-r117-bus-source-mechanism-sweep20",
  "registration": (
    "run-117: THE BUS-SOURCE MECHANISM READ + SWEEP-20 (the harness "
    "lane's desk leg from the r116 handoff: (a) the uab repo captured "
    "to 21/21 text files BYTE-EQUAL vs the live tarball (codeload "
    "main@HEAD, 2,767,852 bytes; 28 members; scripts 01-05 ONLY — the "
    "Table-19/DeltaCE execution code does NOT ship; README ships a "
    "complete quickstart, floor-pinned requirements torch>=2.1, ~8-9 "
    "GB/model data footprint disclosed; .gitignore ignores tests/) "
    "+ (b) THE CODE FINDS: the Stage-A/Stage-B loss ASYMMETRY "
    "[train.py three losses incl. per-position supervised cross-recon "
    "vs onboard.py two losses — self + lam_consensus toward the "
    "STOP-GRAD mean of source codes; O's decoder never saw a source "
    "code in training; the O-column catastrophes +0.27..+0.38 nats "
    "and self +0.045 are TRAINING-REGIME facts before they are "
    "substrate facts] + the whitening form [stats.py: regularized "
    "ZCA, RELATIVE floor rho=1e-2 x mean-eig, ~200K fp64-bumped train "
    "rows, frozen per model] + fp16 activation storage [the "
    "sub-0.05-nat noise-floor candidate] + the eval split = 2% of "
    "DOCUMENTS [get_split eval_frac=0.02] + (c) THE PAPER FINDS: the "
    "DeltaCE protocol pinned [INSERT B(E(A(h))) into B's OWN context — "
    "the Table 19 diagonal = single-state self-swap on held-out "
    "prefixes, the registered r116 control reading STANDS] + the "
    "DUAL-CONTROL face [Table 14 B.3: L -.010 Q -.005 S -.008 F -.002 "
    "O +.043 vs Table 19 diagonal: L -.008 Q -.008 S -.007 F -.002 "
    "O +.045 — the same instrument evaluated twice, DISAGREEING by "
    "0.002-0.003 nats with no reconciliation note; the "
    "control-fires-negative face REPLICATES across instruments; "
    "13th-class display-law entry] + the BASE/INSTRUCT covariate "
    "[Table 8 + configs/models.yaml: main-5 = the three Instruct "
    "sources + Falcon3-3B-Base + OLMo-2-Base — the two anomalous "
    "receivers ARE the main-5's only two base models; base-ness alone "
    "not the poison: onboarded Falcon1B/7B/10B-Base self-FVE "
    ".94-.97] + the TABLE-11 covariate [Falcon leave-one-out endpoint "
    "coverage 99.83 = the main-5's LOWEST] + (d) the cited companions "
    "LOCATED AND READ: Oozeer et al. 2025 [2503.04429, ICML PMLR 267: "
    "cross-model safety-intervention transfer; 'works when the "
    "vocabulary spaces are similar and struggles when distinct' — the "
    "tokenizer axis from the SAFETY side] + Gorbett & Jana 2026 "
    "[2603.18908 'Ventriloquist LLMs' v6: affine maps; success "
    "governed by tokenizer overlap + source scale; asymmetric "
    "strong-to-weak; localized to the final 1-2 layers] — THREE teams "
    "converge on transfer; none names the deciding covariates in the "
    "headline frame; the compatibility bimodal (98.6-99.6 vs 0.1-4.7 "
    "R@1, 'no candidate near the 50% threshold') passes through each "
    "paper's own screen as a gate, not a phenomenon) "
    "+ SWEEP-20 (the watch's FOURTEENTH maintenance read CLEAN at "
    "every layer; the D74 rule's FOURTH ordinary exercise; OWNED "
    "watch-sweep20-r117.py by the NEW D75 counted-replace rule "
    "[every transform asserted at its expected count; the r116 "
    "clone's eight warts w1-w8 registered + cleaned; D75 caught its "
    "author's own bugs LIVE x3 during authoring]; pre-fire gate "
    "GREEN 10/10 [NEW leg-10: duplicate-dict-key census, the w7 "
    "class]; org 5,136 exactly 0/0 TWENTY-FIRST consecutive; "
    "L2/L3 zero — MAINTENANCE 14; law-fit 14/14 zero misses; "
    "certified five 0/0 TWENTY-SECOND; d25 (27,25); D1 ELEVENTH "
    "reading 2,262 vs pred 2,162 (+100 STABLE); tokenhead NINTH "
    "1/1/1 set-equal vs ALL EIGHT chains; 2_epoch THIRTEENTH 4,678 "
    "chain-equal vs all EIGHT [check-sweep20-record-r117.py GREEN "
    "re-reading all eight committed records]; hole rider TENTH "
    "30/9/21/0/0; naming-era NO-CHANGE SEVENTH (70/469); every leg "
    "err null; census 36 = the record's own arithmetic) "
    "+ BET LEDGER: B-BUS-2 0.7 STAYS (mechanism prior now carries "
    "the regime+whitening form); NEW B-BUS-3 0.65 [the covariate "
    "class extends beyond this paper: receiver-side anomalies in "
    "future compatible-pool tables will sort on training-regime and "
    "tokenizer-overlap, not width/FVE; falsified by a large-N table "
    "whose transfer deltas sort cleanly on width/FVE]; NEW bet 0.9 "
    "[a Stage-A retrain with Falcon-Instruct as fourth source "
    "changes the into-Falcon sign structure]; NEW bet 0.75 [the "
    "T14/T19 pair = two different eval draws, not a transcription "
    "slip — the disagreement is systematically signed]",
  ),
  "artifact": "sources/harness-probe/sweep-2026-10/pin-2608.09521.md",
  "headline_metric": "stage_b_loss_terms",
  "run_fn": "null", "swap_fn": "null",
  "params": {"stage_a_losses": 3, "stage_b_losses": 2,
             "stopping": "stop-grad consensus target",
             "zca_rho": 0.01, "eval_frac_docs": 0.02,
             "uab_text_files_captured": 21,
             "uab_byte_equal": True,
             "falcon_t11_coverage": 99.83,
             "sweep20_org": 5136, "sweep20_tokenset": "1/1/1",
             "chains": 8, "bet_B_BUS_2": 0.7,
             "bet_B_BUS_3": 0.65,
             "bet_falcon_instruct_swap": 0.9,
             "bet_t14_t19_two_draws": 0.75},
  "sha_prev": pre_sha[:16]
}

post_bytes = pre_bytes.rstrip(b']\n ') + b',\n ' + json.dumps(
    row, ensure_ascii=False, indent=2).encode() + b'\n]'
post = json.loads(post_bytes)
assert len(post) == 98, len(post)
assert post[-1]['claim_id'] == 'battery-P6-r117-bus-source-mechanism-sweep20'
assert post[-1]['sha_prev'] == pre_sha[:16], (post[-1]['sha_prev'], pre_sha[:16])
pre_prefix = pre_bytes.rstrip(b']\n ')
post_prefix = post_bytes[:post_bytes.rindex(b',')]
assert pre_prefix == post_prefix[:len(pre_prefix)], "prefix drift — ABORT"

post_sha = hashlib.sha256(post_bytes).hexdigest()
print("APPENDED row 98; bytes", len(pre_bytes), "->", len(post_bytes))
print("pre sha (12):", pre_sha[:12])
print("post sha (12):", post_sha[:12])
with open(P, 'wb') as f:
    f.write(post_bytes)
shas_out = {'pre': pre_sha[:12], 'post': post_sha[:12],
            'temporal_line': json.load(open(
                '/Users/curtisfox/.hermes/cache/scratch/r117-th.json'
            ))['temporal_line']}
with open(SHAS_OUT, 'w') as f:
    json.dump(shas_out, f, indent=1)