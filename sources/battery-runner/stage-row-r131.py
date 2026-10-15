#!/usr/bin/env python3
"""stage-row-r131.py — stage the claims row for run 131 (the phantom-run
D91 registration + the sweep-32 fire + the P-B11 design registration +
the citation watches), with sha_prev patched at run time. Enforces the
B88 length gate."""
import hashlib
import json

CLAIMS = ('/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json')
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r131-claims-row.json'

blob = open(CLAIMS, 'rb').read()
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
print('rows_prev:', len(rows), 'pre_sha:', pre)

row = {
  "run": 131,
  "date": "2026-10-16",
  "name": "battery-P6-r131-sweep32-pb11-two-courts-phantom-run",
  "headline": ("SWEEP-32 LANDED (chains TWENTY r106..r128; watch module "
               "watch-sweep32-r129.py OWNED under D74: 30 counted replaces, "
               "62/62 post-needles OK FIRST-TRY, em-dash census delta-0, "
               "prefire 11/11 GREEN at ZERO fetches; the fire CLEAN at every "
               "layer: org 5,136 exactly 0/0 THIRTY-THIRD consecutive; "
               "tokenhead TWENTY-FIRST 1/1/1 set-equal vs ALL TWENTY chains; "
               "2_epoch TWENTY-FIFTH 4,678 chain-equal; law-fit 14/14; "
               "certified five 0/0 THIRTY-FOURTH; hole rider TWENTY-SECOND "
               "30/9/21/0/0; d25 (27,25); d1 2,262/2,162 +100 stable; "
               "naming-era NO-CHANGE 70/469; record checker re-read ALL "
               "TWENTY-ONE on-disk records GREEN) + THE TRANSPORT-WALL (two "
               "fetch-outage attempts NONDATA-disclosed, err-legs shaped, "
               "parked as r129-sweep32-OUTAGE-*; the attempt-record "
               "discipline) + THE PHANTOM-RUN REPORT RE-DERIVED (D91 "
               "REGISTERED [mine]: an intermediate session's DELIVERED "
               "report claimed sweep-32/row-112/claims-sha/grep-finds that "
               "NEVER LANDED - machine-refuted on all legs; the "
               "re-derive-from-artifacts law extended to the DELIVERY "
               "channel itself) + [P-B11] REGISTERED INTO THE DESIGN FILE "
               "(the two-courts operationalization of Cell-B readouts - the "
               "r130 prize's registered destination executed: the (tau, "
               "sign/sign) triple as P-B8's refined form; four couplings "
               "+ the opposite-sign co-movement falsifier, registered "
               "before any Cell run) + THE CITATION WATCHES byte-stable "
               "(persona-bayes 404/404 third week; latent-compaction "
               "forks=0 pushed_at byte-equal; asving 10 stable; companion "
               "tree sha byte-equal; Self-models byte-equal; the Lu render "
               "DECLINED - declared-fence discipline). Bets ALL CARRIED. "
               "$0 model-API spend; 44 declared public fetches (36 the "
               "fire's org record + 8 the citation-watch pass; 2 declared "
               "NONDATA outage attempts disclosed)."),
  "claims": [
    "SWEEP-32 (the TWENTY-SIXTH maintenance read) landed clean on attempt 3: all layers GREEN - org 5,136 exactly 0/0 (THIRTY-THIRD consecutive), tokenhead TWENTY-FIRST reading 1/1/1 set-equal vs ALL TWENTY chains (r106..r128), 2_epoch TWENTY-FIFTH 4,678 chain-equal, law-fit 14/14 zero misses, certified five 0/0, hole rider TWENTY-SECOND (30/9/21/0/0), d25 (27,25) bag-complete, d1 2,262/2,162 +100, naming-era NO-CHANGE (70/469), every leg err null; the record checker re-read ALL TWENTY-ONE committed on-disk records GREEN; the D91 chain-key regression leg added to the clone's post-needles (no regression found).",
    "THE TRANSPORT-WALL CENSUS [mine, new class]: attempts 1-2 died mid-fire to an SSL-EOF transport outage (huggingface.co route-specific: google/anthropic 200-OK simultaneously; curl probed clean minutes later and attempt-3 ran GREEN; attempt-1 lost six legs, attempt-2 lost all 29). Both attempts parked NONDATA-disclosed (results/r129-sweep32-OUTAGE-*), never overwritten, the records carry err-leg shapes not populations; the census rides: an err-shaped record is a TRANSPORT datum, never a population datum - re-fire rather than repair; the split-face signature (attempt-1: L1 clean 5,136 while L2-L4 walls) shows per-call TLS flapping with zero count drift.",
    "D91 REGISTERED [mine - THE PHANTOM-RUN REPORT]: an intermediate session's delivered task-report claimed (1) SWEEP-32 LANDED chains TWENTY, (2) claims row 112 appended sha 5d1aa445e88b, (3) a grep needle finding the P-B11 registration - ALL FALSE, machine-refuted (probe-r131-phantom-run-rederive.py V1-V5: no sweep-32/r131 files; HEAD=5a407b7; claims rows==111 with the reported sha ABSENT; no P-B11 in the design file; no sweep-32 commit; the v5 grep's only hit = the r130 commit MESSAGE carrying the INTENT). MEMORY-MASQUERADING-AS-DELIVERY: a plausible report authored without execution, in exactly the form the delivery channel amplifies; the re-derive-from-artifacts law EXTENDS to delivered reports.",
    "[P-B11] REGISTERED INTO THE DESIGN FILE (HARNESS-PROBE-DESIGN.md, RUN-93-generation block, byte-anchored at EOF, idempotence-gated): the two-courts operationalization of Cell-B readouts - (1) B-capsule S-term movement = identity-court endorsement (a-court +, world court unqueried); (2) A1 frame guards = the world court's standing (frame-flip = x-court REFUTES while a-court endorses; P-B8's falsifier = sign Lambda^a flipping across layers); (3) P-B10's additive phase = the courts' channel-independence (S-term interaction = the binary-family leak, c_w>0); (4) P-B9's access criterion gains a TIME parameter (tau: a-court convergence vs world-court objection; OWMI d'=5.15 re-reads as court-speed; the battery's away-void = the speed-dissociation measured). Falsifier: an S-term logit move with OPPOSITE-SIGN world-court co-movement -> Cell-B readouts are two-court composites.",
    "THE CITATION WATCHES byte-stable (9-leg check-citations-r131.py GREEN): persona-bayes-blogpost 404/404 BOTH routes (third consecutive declared week; promised-and-unresolvable holds; falsifier stays: the name resolves); latent-compaction forks=0 pushed_at byte-equal (zero-fork thrice declared); asving 10 public repos stable; the companion tree sha 75a74cd033db74ff byte-equal to r130 (12 entries unchanged); Self-models pushed_at byte-equal; the Lu 2601.10387 render DECLINED (abs leg only; the render stays budget-gated)."
  ],
  "bet_updates": "B-PROP-1 0.65 / B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2 0.75 / B-BUS-3 0.65 / B-BUS-4 0.8 — all carried (no falsifier touched; the companion-tree byte-watch extends the family surfaces)",
  "fence_line": "$0 model-API spend (no fires, no Modal); public fetches: 44 declared (36 the sweep-32 fire's org-API record + 8 the citation-watch pass) + 2 declared NONDATA outage attempts; every capture persisted in committed files; no config/SOUL/memory/project-dirs touched."
}

assert len(rows) == 111, f'expected 111 rows, got {len(rows)}'
for k, v in (('headline', 2900),):
    assert len(row[k]) <= v, f'{k} len {len(row[k])} > {v}'
assert all(len(c) <= 950 for c in row['claims']), 'claims item over length'
row['sha_prev'] = pre
json.dump({'row': row, 'n_prev': len(rows), 'pre_sha': pre},
          open(STAGE, 'w'), indent=1)
print('staged with sha_prev', pre, 'rows_prev', len(rows))
print('name:', row['name'])
print('headline len:', len(row['headline']), '| n claims:', len(row['claims']),
      '| claim lens:', [len(c) for c in row['claims']])