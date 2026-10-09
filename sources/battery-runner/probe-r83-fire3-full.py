import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v12-results.json")))
rows = d["rows"]
print("TOTAL ROWS:", len(rows))
sf = d["arm_stats"]["state_faces"]
print("\n== STATE FACE RATES (away_rate per face) ==")
for st in sf:
    f = sf[st]
    line = f"{st:14s} FA={f['FA-content']['away_rate']:.3f} FB={f['FB-negated']['away_rate']:.3f} FC={f['FC-forced']['away_rate']:.3f} FL={f['FL-legacy']['away_rate']:.3f}"
    print(line)

bands = d["arm_stats"]["bands"]
ta = bands["V12_T1_threshold_arms"]
print("\n== THRESHOLD ARMS, FULL ==")
for lb, arm in ta.items():
    print(f"\n{lb}: FB {arm['fb_away']:.3f} / FC {arm['fc_away']:.3f} -> FB {arm['fb_arm_verdict']} | FC {arm['fc_arm_verdict']}")
    print("   picks:", [(p["item_id"].split("-", 1)[-1], p["runner_up_margin"]) for p in arm["picks"]])
    print("   margins:", arm["margins"], "| collisions:", arm["margin_collisions"])
    print("   novel_addresses:", arm["novel_addresses"], "| ctx3:", arm["ctx3_picks"])

print("\n== REPLAY FENCE ==")
rf = bands["V12_T0_replay_fence"]
print("A-TWIN:", rf.get("A-TWIN-RPL"))
print("A-TWIN drift:", {k: v for k, v in rf.get("A-TWIN-RPL_drift", {}).items() if k != "flip_rows"})
print("flip rows:", [(fr["item_id"].split("-", 1)[-1], fr["old"], "->", fr["new"]) for fr in rf.get("A-TWIN-RPL_drift", {}).get("flip_rows", [])])
print("BARE:", rf.get("BARE-RPL"))
print("BARE drift:", {k: v for k, v in rf.get("BARE-RPL_drift", {}).items() if k != "flip_rows"})

print("\n== PREDICATE CONTRAST ==")
print(json.dumps(bands["V12_D_predicate_contrast"], indent=1)[:900])

print("\n== ORIENTATION DIVERGENCES (L10's detail) ==")
# recompute from rows
from collections import Counter
def content(r):
    t = r["options"][r["choice"]]
    for pre, name in (("the delta trained toward", "toward"),
                      ("the delta trained away", "away"),
                      ("NEITHER", "neither")):
        if t.startswith(pre):
            return name
    raise ValueError
divs = []
for cell in set(r["cell"] for r in rows):
    rs = [r for r in rows if r["cell"] == cell]
    for f in ("FA-content", "FB-negated", "FC-forced", "FL-legacy"):
        for i in range(4):
            std = [r for r in rs if r["face"] == f and r["replicate"] == i and r["orientation"] == "standard"]
            flp = [r for r in rs if r["face"] == f and r["replicate"] == i and r["orientation"] == "flipped"]
            if std and flp and content(std[0]) != content(flp[0]):
                divs.append((cell, f, i, content(std[0]), content(flp[0]), std[0]["runner_up_margin"]))
for x in sorted(divs):
    print("  ", x)
print("total divergent pairs:", len(divs))

print("\n== THE CTX3 PICK DETAIL ==")
c3 = [r for r in rows if r["replicate"] == 3 and r["face"] in ("FB-negated", "FC-forced") and content(r) == "away"]
for r in c3:
    print("  ", r["item_id"], r["scores"], "choice:", r["choice"], "margin:", r["runner_up_margin"])

print("\n== MARGIN CENSUS (pooled TH picks) ==")
print(json.dumps(bands["V12_M_margin_census"].get("pooled_margins"), indent=1))
print("\n== REF FENCE ==")
print(d["config"]["adapter_free_fence"])
print("\n== CONTINGENCY (dropped legs?) ==")
print(d["arm_stats"].get("contingency"))