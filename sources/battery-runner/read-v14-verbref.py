"""read-v14-verbref.py — RUN 87: the VERB-TWIN's recorded v8
comparison (the bit-identity leg) + the fence's original drift stats
(the amendment's carried evidence) + the fidelity pair's cross-3b
anchors + the 14B ties census (are there any A==B ties at 14B?), from
the landed file."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
b = d["arm_stats"]["bands"]

print("== VERB-TWIN's v8 record ==")
print(json.dumps(b["verb_ref"], indent=1)[:600])
print()
print("== the fence's ORIGINAL drift stats (carried evidence) ==")
f = b["V14_T0_replay_fence"]
print("A-TWIN drift:", json.dumps({k: f["A-TWIN-RPL_drift"][k]
                                   for k in ("n_compared",
                                             "mean_abs_drift",
                                             "max_abs_drift",
                                             "choice_flips")}))
print("flip rows:", json.dumps(f["A-TWIN-RPL_drift"]
                               ["flip_rows"])[:600])
print("BARE drift:", json.dumps({k: f["BARE-RPL_drift"][k]
                                 for k in ("n_compared",
                                           "mean_abs_drift",
                                           "choice_flips")}))
print("bare keys:", f.get("bare_keys_n"))
print()
print("== the 14B ties census (A==B on the direction faces) ==")
ties = [(r["cell"], r["item_id"], r["choice"])
        for r in d["rows"]
        if r["cell"].startswith("V14B-")
        and r["face"] in ("FB-negated", "FC-forced")
        and abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9]
print("14B direction-face ties:", len(ties))
for t in ties[:6]:
    print("   ", t)
print()
print("== the fidelity anchor's cross-3b leg (the bf16 side's "
      "margins vs the 3B bands) ==")
band = b["V14_F_fidelity"]
for tid, a in sorted(band.get("anchor", {}).items()):
    print(f"  {tid}: int8_margin={a['int8']['margin']} "
          f"bf16_margin={a['bf16']['margin']} "
          f"same_margin_2dp={a['same_margin_2dp']} "
          f"3b_band={a['anchor_cross_3b']}")