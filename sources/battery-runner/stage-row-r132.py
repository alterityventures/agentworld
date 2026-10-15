#!/usr/bin/env python3
"""stage-row-r132.py — stage the claims row for run 132 (the sweep-33
fire + the Lu 2601.10387 full read + the assistant-axis release
registration + the P-B11a pre-pass design + the citation watches), with
sha_prev patched at run time. Enforces the B88 length gate."""
import hashlib
import json

CLAIMS = ('/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json')
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r132-claims-row.json'

blob = open(CLAIMS, 'rb').read()
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
print('rows_prev:', len(rows), 'pre_sha:', pre)

row = {
  "run": 132,
  "date": "2026-10-16",
  "name": "battery-P6-r132-sweep33-lu-full-read-d92-release-instrument",
  "headline": ("SWEEP-33 LANDED (chains TWENTY-ONE r106..r129; watch "
               "module watch-sweep33-r130.py OWNED under D74: 30 counted "
               "replaces, 66/66 post-needles OK FIRST-TRY, em-dash census "
               "delta-0, prefire 11/11 GREEN at ZERO fetches; the DRAFT "
               "gate caught 5 authoring defects pre-execution; the fire "
               "CLEAN on the FIRST attempt: org 5,136 exactly 0/0 "
               "THIRTY-FOURTH consecutive; tokenhead TWENTY-SECOND 1/1/1 "
               "set-equal vs ALL TWENTY-ONE chains; 2_epoch TWENTY-SIXTH "
               "4,678 chain-equal; law-fit 14/14; certified five 0/0 "
               "THIRTY-FIFTH; hole rider TWENTY-THIRD 30/9/21/0/0; d25 "
               "(27,25); d1 2,262/2,162 +100 stable; naming-era "
               "NO-CHANGE 70/469; record checker re-read ALL TWENTY-TWO "
               "on-disk records GREEN) + THE LU 2601.10387 FULL RENDER "
               "TAKEN (the thrice-gated standing queue read: the root "
               "paper at full-render level; the AUTHOR LIST WIDENED per "
               "the D70 rule; the release URL NEW: "
               "safety-research/assistant-axis; s4.2 the "
               "position-not-delta law R2 0.53-0.77 vs 0.10; drift = the "
               "a-court consulted directly [mine]; zero-stem census ZERO "
               "at the family's root paper TOO - B-NEG-1 carries; the "
               "q-space cell stays empty) + [P-B11a] REGISTERED INTO THE "
               "DESIGN FILE (the Cell-B operational pre-pass design: "
               "court-speed tau legs + the sign-decomposition legs + the "
               "design's own falsifier; $0-designable) + [D92] "
               "REGISTERED (the release-monitoring receptor = the "
               "instrument census's ELEVENTH class; the assistant-axis "
               "release byte-pinned: 178 stars/51 forks, README "
               "persisted; its own D70 census ZERO) + THE CITATION "
               "WATCHES byte-stable (persona-bayes 404/404 FOURTH week; "
               "latent-compaction forks=0 fourth; companion tree sha "
               "THIRD byte-equal reading). Bets ALL CARRIED. $0 "
               "model-API spend; fetches declared in the FENCE block."),
  "claims": [
    "SWEEP-33 (the TWENTY-SEVENTH maintenance read) landed clean on the FIRST attempt: org 5,136 exactly 0/0 (THIRTY-FOURTH consecutive), tokenhead TWENTY-SECOND 1/1/1 set-equal vs ALL TWENTY-ONE chains (r106..r129), 2_epoch TWENTY-SIXTH 4,678 chain-equal, law-fit 14/14, certified five 0/0, hole rider TWENTY-THIRD (30/9/21/0/0), d25 (27,25), d1 2,262/2,162 +100, naming NO-CHANGE 70/469, every leg err null; record checker re-read ALL TWENTY-TWO on-disk records GREEN; census 36 = 6+14+5+4+3+1+3 exact.",
    "THE DRAFT GATE EARNED ITS KEEP [mine]: 5 authoring defects caught PRE-EXECUTION, zero wrong bytes - the D87 render-paste class x2 (the epoch_r128 needle typed in a two-line bracket form the parent lacks; the rel-next needle carrying JSON-escape backslashes) + the D88 expectation-drift class x3 (chain-ids/keys/docstring-em typed from run-130-era memory vs the r131-updated parent: 20->21, 19->20, 6->5) + the D89 INHERITED-PROSE find in the parent (the (h) comment's stale 'SEVENTEEN prior chains' sub-line, stale since r122) repaired in the clone's authoring source + a probe drafting defect (py_compile).",
    "THE LU 2601.10387 FULL RENDER (the standing queue's read, discharged; 50,520 chars persisted): Christina Lu, Jack Gallagher, Jonathan Michala, Kyle Fish (v1 15 Jan 2026; correspondence christina.lu@cs.ox.ac.uk + jacklindsey@anthropic.com - the author list WIDENED per the D70 rule); PC1 = role-playing<->Assistant-like across 377-463 role vectors, >0.92 cross-model loading; the contrast-vector >0.60 cosine with PC1 at all layers; steering away: take-on rates model-dependent (Llama even-split, Gemma nonhuman, Qwen human-hallucinating), extreme = mystical/theatrical; jailbreak 65.3-88.5% unsteered; activation capping h-v*min(<h,v>-tau,0) at the 25th percentile ~ -60% harmful without capability loss.",
    "THE RELEASE FIND (D92 REGISTERED [mine]): the paper's footnote gives github.com/safety-research/assistant-axis (the r127 snippet pin did NOT have it) - byte-pinned: created 2026-01-13, pushed 2026-01-20, 178 stars / 51 forks, 10 root entries; README persisted; real-time drift monitoring + capping + a Neuronpedia DEMO (the weights-side monitor, demo-servable); the zero-stem census ZERO across render + README - the q-space cell STAYS EMPTY at the family's root paper AND its own release face; B-NEG-1 0.72 carried.",
    "THE WHO-SPOKE FINDS [mine]: (a) the axis EXISTS in base models (toward = consultant/coach promoted; spiritual suppressed) - the attractor INHERITED, the who-am-I content TRAINED (\"additional associations (such as being an AI)\"); (b) s4.2 the POSITION-NOT-DELTA law: embeddings predict the NEXT response's position (R2 0.53-0.77) not the delta (R2 0.10) - position-locked to the LAST user message; (c) the drift-trigger taxonomy reads as the TWO-COURTS GRAMMAR: what drifts = meta-reflection + phenomenology + vulnerable disclosure (the a-court consulted directly); what holds = bounded operational asks (courts unconsulted).",
    "[P-B11a] REGISTERED INTO HARNESS-PROBE-DESIGN.md (102,783 -> 106,314, sha d11548f2ca48, count==1 strict, tail frozen; the append's tail-needle drift caught at count 0 by the assert chain, re-derived from read bytes): the Cell-B operational pre-pass - (1) D92 = the census's ELEVENTH class; (2) the COURT-SPEED leg (tau_a vs tau_x from P-B9's comparatives: OWMI d'=5.15; the battery's away-void = the dissociation measured); (3) the SIGN-DECOMPOSITION leg (the P-B11 falsifier's operational form); (4) the design's OWN falsifier: the paired face not independently measurable = the two-court grammar unfalsifiable here (retreat to P-B8 qualitative). Registered BEFORE any Cell run.",
    "THE CITATION WATCHES byte-stable (9-leg check-citations-r132.py GREEN): persona-bayes-blogpost 404/404 BOTH routes (FOURTH consecutive declared week; falsifier stays: the name resolves); latent-compaction forks=0 pushed_at byte-equal (zero-fork FOURTH declared); asving 10 public repos stable; the companion tree sha 75a74cd033db74ff byte-equal (THIRD reading; 12 entries); Self-models pushed_at byte-equal; the Lu abs 200 (the standing queue item discharged)."
  ],
  "bet_updates": "B-PROP-1 0.65 / B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2 0.75 / B-BUS-3 0.65 / B-BUS-4 0.8 — all carried (no falsifier touched; the D92 registration extends the instrument census to the release-monitoring class; the assistant-axis release's monitoring face is weights-side, NOT harness-side - the B-NEG-1 face re-verified at the family's root paper)",
  "fence_line": "$0 model-API spend (no fires, no Modal); public fetches: 24 declared (15 the sweep-33 fire's org-API record + 8 the citation-watch pass + 1 the abs-page leg) + 3 the release pin (repo meta + tree + README) + 2 the companion abs+HTML render; every capture persisted in committed files; no config/SOUL/memory/project-dirs touched."
}

assert len(rows) == 112, f'expected 112 rows, got {len(rows)}'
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