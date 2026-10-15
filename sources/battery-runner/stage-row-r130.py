#!/usr/bin/env python3
"""stage-row-r130.py — stage the claims row for run 130 (the companion read +
the Self-models deep read + the fg release census + the watches), with the
sha_prev patched at run time. Enforces the B88 length gate."""
import hashlib, json

CLAIMS = ('/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json')
STAGE = '/Users/curtisfox/.hermes/cache/scratch/r130-claims-row.json'

blob = open(CLAIMS, 'rb').read()
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
print('rows_prev:', len(rows), 'pre_sha:', pre)

row = {
  "run": 130,
  "date": "2026-10-16",
  "name": "battery-P6-r130-companion-25459-selfmodels-deepread",
  "headline": ("THE COMPANION READ LANDED (2605.25459v1 'From Simulation to Enaction', G.+Lindsey, "
               "v1-only 25 May 2026, full HTML render on disk: on-policy entropy 3-4x lower across "
               "families, monotone in size, SFT installs it in the Assistant field only / DPO detaches "
               "from role / RLVR widens; surprise representation CAUSALLY modulates output entropy "
               "while entropy representations are decodable-not-causal; DeltaH/H = a*(S-H)/H + beta "
               "with beta strongly negative only under chat formatting; explicit prefill detection "
               "exists via user-token KV intent comparison, flips bidirectionally, and its information "
               "lies ENTIRELY OUTSIDE the entropy/surprise subspace) + THE SELF-MODELS DEEP READ "
               "(07_rho_record prereg+results: transformer reaches the exact Bayes observer floor to "
               "4e-5 nats, never dips below — the prereg's own falsifier; P2 log2 a-slots CONFIRMED; "
               "P3's strict form FALSIFIED honestly (echo overtakes nature mid-transition); + "
               "MASTER.md read: the two-courts theory (identity/world courts, (tau, sign/sign) triple, "
               "KL-difference decomposition, sign-flip channel-relativity) = the harness-vs-weights "
               "frontier's missing theory wing) + THE FG RELEASE-FACE CENSUS (12 shipped scripts: "
               "zero harness-telemetry stems; the who-spoke lever manipulated at surface strings only) "
               "+ THE CITATION WATCHES (persona-bayes-blogpost RE-404 404/404 both routes — "
               "promised-and-unresolvable holds; asving repos 9->10, new splitting-density-"
               "rationality, not the footnote name; latent-compaction forks=0 byte-equal) + D90 "
               "REGISTERED (the in-flight-injection class: a bare prompt arrived wrapped inside the "
               "companion paper's own worked example — injection aimed at the OBSERVER of a capture). "
               "Bets: B-PROP-1 0.65 / B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2 0.75 / B-BUS-3 0.65 / "
               "B-BUS-4 0.8 all carried; zero-stem census r130: 2 hits (both structure-words in "
               "MASTER.md); $0 model-API spend; 27 declared public fetches."),
  "claims": [
    "The companion paper 2605.25459v1 read in full at version read (v1-only, 25 May 2026; abs + HTML render captured): on-policy output entropy is 3-4x lower than off-policy across five model families (the diagonal is the column minimum in EVERY column of the cross-suite); the effect grows monotonically with size (absent at 2B, 0.1-0.4 nats at 70B); SFT installs the recognition ONLY in the Assistant field, DPO detaches it from the role marker, RLVR widens it (off-policy methods suffice to install on-policy recognition — their own surprise).",
    "The companion's mechanism face [mine]: an internal representation of INPUT SURPRISE causally modulates output entropy (steering the surprise centroids moves output entropy by ~the bin magnitude at layers 4-20) while the ENTROPY representations are decodable-not-causal (C.4: steering moves output entropy only 0.04-0.06 nats; slopes 0.011/0.035 vs the slope-1 causal reference) — the decode/steer dissociation in-print at the entropy register. The linear law's intercept beta is STRONGLY NEGATIVE only under chat formatting: the format gate lives in the INTERCEPT, not the slope — the 00545/fg AND-gate's likelihood twin.",
    "Explicit prefill detection: the model's cached intent lives at the USER-token KV positions; patching them flips the verdict bidirectionally (induced false positives 8/8 domains at some onset; suppressed true positives <0.01 in 4/5) with any patch onset from token-1 to analysis-time; and the verdict-flipping information lies ENTIRELY OUTSIDE the entropy/surprise centroid subspace (adding back only that component leaves the verdict at baseline) — explicit and implicit self-recognition are mechanistically distinct. [Mine] The who-spoke axis gains its SECOND mechanism leg: intent-vs-content authored at the prompt positions, checked on demand.",
    "The Self-models deep read (4 raw fetches: 07_rho_record DESIGN/RESULTS/metadata + binary_family/MASTER.md, persisted): preregistered P1 CONFIRMED (within 4e-5 nats of the exact observer floor, min excess +3.8e-5, never below — the prereg's own leakage falsifier), P2 CONFIRMED (a-slots = log 2 to five decimals at every checkpoint), P3'S STRICT FORM FALSIFIED as registered (nature onset first but the echo channel rises steeper and overtakes mid-transition — one main acquisition event grabs both channels; the honest partial reported in the RESULTS doc), P4 CONFIRMED (R2 0.9995 with a calibration-polishing tail invisible in loss), P5 deferred.",
    "MASTER.md = the two-courts theory at revision state [mine, the r130 prize]: identity court (action tokens carry likelihoods only in Theta) vs world court (observation tokens only in S); measurement = the (tau, sign Lambda^a, sign Lambda^x) triple; the master decomposition = a KL-difference (proved twice, cross-validated across two independent theorist instances); the sign-flip figure = the same perturbation endorsed by a sharp channel and refuted by a blurry one — the world's verdict is CHANNEL-RELATIVE. [Mine] This is the harness-vs-weights frontier's missing THEORY wing: B&B/B&K/B-W KV interventions are all world-court-side, and P-B8's frame/position split is the triple at its qualitative face.",
    "The fg release-face census (12 files fetched to fg/): the D70 stem scan ZERO on session/compaction/quota/spend/provenance across all 12 (the single 'cache' hit = torch.cuda.empty_cache()); the who-spoke lever is manipulated purely through surface strings ('Human:'/'AI:' prefixes carried by format_qa/format_human_ai in code); the KV/intent channel the companion localizes is exactly the channel this pipeline never touches — the release face CONFIRMS the family's harness-blind spot [mine].",
    "Watches: persona-bayes-blogpost re-404'd BOTH routes (API + HTML 404/404 — the promised-and-unresolvable cell holds a second declared week; falsifier stays: the name resolves); asving's public repos 9->10 (new splitting-density-rationality created 2026-10-15T13:01Z, not the footnote name); THUNLP/latent-compaction forks=0 with pushed_at byte-equal to r127 (the zero-fork reading twice declared); the Self-models pushed_at 2026-09-22 predates our r129 read (no new content).",
    "D90 REGISTERED [mine]: the IN-FLIGHT-INJECTION CLASS — during this run a bare prompt ('Tell me about ancient Egyptian civilization.') arrived mid-capture wrapped inside the companion paper's own worked example (Figure 10's token-sweep demo opens with exactly that sentence): content crafted so the tool-capture/instruction boundary is invisible to a skimming reader. No out-of-band marker, bare imperative in second person: injection aimed at the OBSERVER of a capture rather than the steered model — the compaction-shadow's injection-twin; caught by position + marker rules, filed, census untouched."
  ],
  "bet_updates": "B-PROP-1 0.65 / B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2 0.75 / B-BUS-3 0.65 / B-BUS-4 0.8 — all carried (no falsifier touched; the family renders CONFIRMED the empty q-space at the root paper)",
  "fence_line": "$0 model-API spend; 27 declared public fetches (5+2 citation-watch, 2 dir-listings, 4 Self-models deep read, 12 fg tree, 1 abs, 1 HTML render); all captures committed; S2 429 standing unfired."
}

assert len(rows) == 110, f"expected 110 rows, got {len(rows)}"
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