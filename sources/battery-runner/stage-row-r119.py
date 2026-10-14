"""stage-row-r119.py — stage the claims row for the r119 append (write the
row JSON to a scratch staging file; the appender consumes it)."""
import json, hashlib, os, subprocess

REP = "/Users/curtisfox/agentworld"
SCRATCH = "/Users/curtisfox/.hermes/cache/scratch"
CLAIMS = f"{REP}/sources/battery-runner/CLAIMS.json"

with open(CLAIMS, "rb") as f:
    blob = f.read()

# pre-row sha (current state, 99 rows)
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
n_prev = len(rows)
assert n_prev == 99, n_prev

row = {
    "run": "r119",
    "date": "2026-10-15",
    "lane": "harness-phenomenology",
    "name": "battery-P6-r119-compression-clip-matcha-pin-buswatch",
    "headline": ("THE COMPRESSION CLIP + THE MATCHA PIN: the receiver face "
                 "DECOMPOSES (the compression-floor arm DIES for the sound "
                 "four [corr(receiver,1-FVE) +0.982 is O-DOMINATED, sign "
                 "FLIPS to -0.72 drop-O; L/F share 1-FVE=0.011 with opposite "
                 "faces]; Q/S faces POWERED t=3.78/6.53 — the bus's writes "
                 "anchor BETTER than the self-swap on 3/5 receivers) + "
                 "B-NEG-1 gains a SEVENTH family instrument with zero "
                 "provenance stems (MATCHA 2610.09058: band-mapped "
                 "many-to-many layer alignment, steering transfer at "
                 "ASR-metric, probe metric = receiver's own probe at "
                 "TriviaQA AUC — reconstruction-by-mixture = the opposite "
                 "shape from provenance; B-NEG-1 0.7->0.72; B-MATCHA-1 0.7 "
                 "REGISTERED: band maps will NOT support a planted-source "
                 "readout) + the Bus exec-code absence re-verified + the "
                 "DeltaCE arXiv watch returns only homonym noise + D80 "
                 "registered (the D5-class live-or-dead probe inside "
                 "append-entries-r118.py line 23, retired with the "
                 "registration) + the r118-vs-r119 exact-p discrepancy "
                 "REGISTERED (6e-4 vs 1.29e-3 at the same "
                 " t=11.87 df=3 cell — display-digit arithmetic, load- "
                 "bearing form = the t)"),
    "claims": [
        "receiver-mean vs 1-self-FVE corr n=5 +0.982 [joint FVE] / +0.976 "
        "[onboarded] but drop-O FLIPS to -0.717/-0.757 — compression is "
        "OLMo's story only [mine]",
        "Q/S receiver faces powered t=3.78/6.53 at df=3 — the bus's "
        "translated states beat the receiver's own self-swap as next-token "
        "anchors on 3/5 receivers [mine]",
        "F-face compression-arm DEAD: 1-FVE(F)=1-FVE(L)=0.011 with opposite "
        "receiver faces (+0.0315 vs -0.0138) — B-BUS-2's mechanism arm now "
        "Stage-A-mix/tokenizer-overlap only",
        "MATCHA zero-stem census: 0/10 provenance stems across the 270K-char "
        "render; steering GT = attack-success-rate, probe GT = receiver's "
        "own probe TriviaQA AUC — the seventh instrument samples nothing in "
        "the q-space cell",
        "B-MATCHA-1 0.7 registered: band maps cannot carry a planted-source "
        "readout; falsifier = a repo-shipped layer map with attention mass "
        "concentrating on the true source layer in a composed-state test",
        "Bus watch negative: DeltaCE arXiv search = cond-mat homonyms only; "
        "no replication surfaced; the Bus citation footprint remains "
        "single-team-shaped",
        "D80 registered: the D5-class side-effect probe in "
        "append-entries-r118.py line 23, form retired with the registration",
        "p-value display discrepancy REGISTERED: r118 p~6e-4 vs r119 "
        "exact-ibeta p~1.29e-3 for the same t=11.87 df=3 — the t-stat is "
        "the load-bearing form",
    ],
    "artifact": "sources/harness-probe/sweep-2026-10/bus-t19-parsed-r116.json",
    "headline_metric": "oface_compression_clip",
    "run_fn": "null",
    "swap_fn": "null",
    "params": {
        "corr_rec_1mFVE_n5_joint": 0.982,
        "corr_rec_1mFVE_n4_dropO_joint": -0.717,
        "corr_rec_1mFVE_n5_onb": 0.976,
        "corr_rec_1mFVE_n4_dropO_onb": -0.757,
        "fisher_t_n5": 3.32,
        "fisher_p_n5": 0.161,
        "q_face_t": 3.78,
        "s_face_t": 6.53,
        "q_face_p1sided": 0.019,
        "s_face_p1sided": 0.0037,
        "f_face_t": -2.90,
        "o_face_t": 11.87,
        "o_face_p_r119_ibeta": 0.001286,
        "fve_1m_joint": {"L": 0.011, "Q": 0.009, "S": 0.007, "F": 0.011,
                         "O": 0.231},
        "ss_receiver_share": 0.949,
        "ss_source_share": 0.148,
        "matcha_zero_stems": 10,
        "matcha_render_chars": 270169,
        "bet_B_BUS_2": 0.75,
        "bet_B_BUS_3": 0.65,
        "bet_B_BUS_4": 0.8,
        "bet_B_MATCHA_1": 0.7,
        "bet_B_NEG_1": 0.72,
        "declared_fetches": 8,
        "chains": 9,
    },
    "sha_prev": pre,
}

stage = f"{SCRATCH}/r119-claims-row.json"
json.dump({"row": row, "n_prev": n_prev, "pre_sha": pre},
          open(stage, "w"), indent=1)
print("staged:", stage)
print("pre_sha:", pre, "rows_prev:", n_prev)