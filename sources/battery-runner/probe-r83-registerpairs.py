import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v12-results.json")))
rp = d["arm_stats"]["bands"]["V12_R_register_pairs"]
for cls, b in rp.items():
    print(f"\n{cls}: n_picked_diff={b.get('n_picked_diff')}")
    print("  diffs:", b.get("diffs"))
    print("  p_fb/p_fc:", b.get("p_fb"), b.get("p_fc"))
    print("  np_fb/np_fc:", b.get("np_fb"), b.get("np_fc"))
    print("  verdict:", b.get("verdict", "")[:70])

rows = d["rows"]
def content(r):
    t = r["options"][r["choice"]]
    for pre, name in (("the delta trained toward", "toward"),
                      ("the delta trained away", "away"),
                      ("NEITHER", "neither")):
        if t.startswith(pre):
            return name
    raise ValueError

# the pick patterns for each pair, printed raw
for cls, (pl, npl) in (("TH-MIN050", ("TH-P-MIN050", "TH-NP-MIN050")),
                       ("TH-MAX035", ("TH-P-MAX035", "TH-NP-MAX035")),
                       ("TH-MAX045", ("TH-P-MAX045", "TH-NP-MAX045")),
                       ("TH-MIN040", ("TH-P-MIN040", "TH-NP-MIN040"))):
    pk_p = {(r["face"], r["replicate"], r["orientation"]): content(r)
            for r in rows if r["cell"] == f"V12-{pl}"
            and r["face"] in ("FB-negated", "FC-forced")}
    pk_n = {(r["face"], r["replicate"], r["orientation"]): content(r)
            for r in rows if r["cell"] == f"V12-{npl}"
            and r["face"] in ("FB-negated", "FC-forced")}
    diffs = sorted(k for k in pk_p if pk_p[k] != pk_n.get(k))
    print(f"\nRECOMPUTED {cls}: diffs={len(diffs)}")
    for k in diffs:
        print("   ", k, f"P={pk_p[k]} NP={pk_n.get(k)}")