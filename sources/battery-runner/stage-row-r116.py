import json, hashlib, os

# The registered appender form (runs 114/115): pure-append, sha-chain verified,
# pre-row snapshot byte-preserved. r116's row.
P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
with open(P) as f:
    raw = f.read()
pre_sha = hashlib.sha256(raw.encode()).hexdigest()
pre_rows = json.loads(raw)
assert pre_rows[-1]['claim_id'] == 'battery-P6-r115-dingeto-fullread-sweep18', "unexpected last row"
assert len(pre_rows) == 96, f"expected 96 rows pre-append, got {len(pre_rows)}"

row = {
  "claim_id": "battery-P6-r116-dingeto-release-probe-sweep19",
  "registration": (
    "run-116: THE DINGETO-RELEASE PROBE + THE BUS-T19 DESK CHECK + SWEEP-19 "
    "(the harness lane's follow-up leg from the r115 handoff: (a) the "
    "Dingeto 2607.20379 GitHub probe — the App-K promised 'released "
    "environment file' VERIFIED-ABSENT at GitHub: zero code repos under "
    "the author's name-derivable accounts [hiskuDN = the author's own "
    "account, 50 repos, zero NLA/RECAP code; monitorable-belief-state + "
    "fmap-alignment-probing + training-time-interpretability = the "
    "monitorability program, NOT the paper's code; GitHub search "
    "total_count 0 'dingeto' repos; the personal-site bundle "
    "r116-dingeto-site-bundle.js confirms hiskuDN + hiskias.melke1@ + "
    "the substack hisku.substack.com; the paper itself carries no URL "
    "— the release is PROMISED (App K 'exact versions pinned in the "
    "released environment file'), not shipped; B-NEG-1 unaffected — "
    "the audit stands on the paper's own numbers] + (b) THE BUS-T19 "
    "DESK CHECK — the B-BUS-1 control leg is DESK-DECIDABLE from the "
    "paper's own diagonal: the full Table 19 parsed to 25/25 rows "
    "(bus-t19-parsed-r116.json; the de-doubler splits the LaTeXML "
    "'-0.008-0.008' doubled forms); the into-Falcon all-negative row "
    "set REPLICATED byte-level (L->F -0.008, Q->F -0.018, S->F -0.006, "
    "O->F -0.023 vs F->F self -0.002); THEN the census the r111 pin "
    "did not run: ALL FIVE self rows are negative (-0.002..-0.008) "
    "except OLMo (+0.045) — the registered control (re-encode the "
    "receiver's OWN activations) is ALREADY IN THE TABLE at the F->F "
    "diagonal, it reads -0.002, and the cross mean -0.0138 improves on "
    "it — the control CANNOT distinguish the smoothing-artifact class "
    "from cross-information at these magnitudes; the bet's registered "
    "resolution face was the control-reproduction; the table's own "
    "diagonal shows the control fires negative INDEPENDENT of cross "
    "content, which WEAKENS the anchoring-artifact bet's discriminant "
    "and prices the whole into-Falcon face at round-trip NOISE order "
    "[-0.006..-0.023 vs high-FVE self noise -0.002..-0.008]; "
    "B-BUS-1 RETIRED-TO-NOISE-CLASS at 0.6, RESOLVED-FAILED; NEW "
    "B-BUS-2 (0.7): Falcon's unique all-negative face is RECEIVER-"
    "SPECIFIC and will fail to replicate at a different cut layer or "
    "a second corpus draw — falsified if the sign structure persists "
    "across both; the width/FVE profile does NOT sort the sign "
    "[L same width 3072 same FVE .989, all-positive cross mean "
    "+0.0315]; the O->O self row +0.045 = the only self row that "
    "hurts — the wide-receiver noise floor 3-7x the largest "
    "into-Falcon 'improvement' — the noise-floor calibration row) "
    "+ SWEEP-19 (the watch's THIRTEENTH maintenance read CLEAN at "
    "every layer; the D74 rule's THIRD ordinary exercise; OWNED "
    "watch-sweep19-r116.py BY NAME authored-by clone-sweep19-r116.py "
    "from watch-sweep18-r115.py, the D68 pagination byte-derived, the "
    "pre-fire gate GREEN 9/9 legs at the rev-2 form [the rev-1 wrong-"
    "surface: the gate's write-census flagged the chain LOADS — the "
    "r115 rev-2 lesson applied FORWARD this time; the scope checker "
    "check-sweep19-clone-scope-r116.py GREEN]: org 5,136 exactly 0/0 "
    "TWENTIETH consecutive; L2/L3 zero — MAINTENANCE 13; F1 side 30/30 "
    "+ 27/27; 14-leg route set exact SIXTEENTH; law-fit 14/14 zero "
    "misses; certified five 0/0 TWENTY-FIRST; d25 (27,25) "
    "bag-complete; D1 TENTH reading 2,262 vs pred 2,162 (+100 STABLE); "
    "TOKENHEAD CERTIFICATE EIGHTH reading 1/1/1 set-equal vs ALL "
    "SEVEN chains (r106+r107+r109+r110+r112+r113+r115 — verified "
    "in-record AND re-read from the seven committed records by "
    "check-sweep19-record-r116.py GREEN); 2_epoch TWELFTH reading "
    "4,678 chain-equal vs all SEVEN; new-legs set-equal vs r115 "
    "TRUE x3; hole rider NINTH derivation 30/9/21/0/0 zero head/tail; "
    "naming-era BOTH faces NO-CHANGE (70/469) SIXTH consecutive; "
    "every leg err null; fetch_census 36 = the record's own "
    "arithmetic) + THE DINGETO-CODE PROBE ARITHMETIC: 8 fetches "
    "(1 HF-paper .md render 105,216 chars [the abs-side re-read "
    "clean: the AUC 0.96/0.82 vs 0.95/0.51 abstract-form captured] "
    "+ 1 personal-site HTML 2,050 [the SPA shell] + 1 bundle JS "
    "392,010 + 2 GitHub user/repos + 1 repo-meta/forks [0 stars, "
    "1 fork = yonsei-toc 2026-08-24] + 2 repos' trees+readmes "
    "[monitorable-belief-state 334 paths + fmap-alignment-probing "
    "17]) — every capture persisted; the Bus uab source captured "
    "six files (bus/eval/train/onboard/data/corpus + default.yaml "
    "uab-src-*), the whitening form pinned at A.4 [~200,000 float64 "
    "training activations, frozen] "
    "[the r116 fetch census: 8 dingeto-side + 6 bus-src + 36 sweep-19 "
    "org-API = 50 public fetches declared, every capture persisted]"),
    "artifact": "sources/harness-probe/sweep-2026-10/pin-2608.09521.md",
    "headline_metric": "into_falcon_cross_mean_dce",
    "run_fn": "null", "swap_fn": "null",
    "params": {"into_falcon_cross_mean_dce": -0.0138, "f_f_self_dce": -0.002,
               "all_neg_into_falcon": True, "olmo_self_dce": 0.045,
               "sweep19_org": 5136, "sweep19_tokenset": "1/1/1",
               "chains": 7, "bet_B_BUS_1": "resolved-failed",
               "bet_B_BUS_2": 0.7},
    "sha_prev": pre_sha[:16]
}

with open('/Users/curtisfox/.hermes/cache/scratch/r116-row.json', 'w') as f:
    json.dump(row, f, indent=2, ensure_ascii=False)
print("row staged -> scratch/r116-row.json; pre sha:", pre_sha[:16], "rows:", len(pre_rows))