import json

p = "/Users/curtisfox/agentworld/sources/battery-runner/results/battery-exec-2-stage2-p6-v9-results.json"
d = json.load(open(p))
cfg = d["config"]
print("run_id:", d["run_id"])
print("cells:", cfg.get("cells"))
print("ia_subject_builder:", str(cfg.get("ia_subject_builder"))[:300])
print("contingency:", json.dumps(d["arm_stats"].get("contingency", {}), indent=1)[:900])
rf = d["arm_stats"]["bands"]["replay_fence"]
print("ia_leg_loaded:", rf.get("ia_subject_leg_loaded"))
for k in ("A-TWIN-RPL", "IA-SUBJECT", "BARE-RPL"):
    if k in rf:
        print(k, ":", {kk: rf[k][kk] for kk in ("intersection", "new_unique", "old_unique")})
    dr = rf.get(k + "_drift") or {}
    print(k, "drift: mean", dr.get("mean_abs_drift"), "max", dr.get("max_abs_drift"),
          "flips", dr.get("choice_flips"))
bands = d["arm_stats"]["bands"]
print("dose verdict:", bands["V9_D_dose_fork"].get("verdict", "(full form — no verdict key)")[:160])
fork = bands.get("V9_D_dose_fork", {})
print("verb3e:", fork.get("verb3e"))
print("verb2e_live:", fork.get("verb2e_live"))
print("rows:", len(d["rows"]))
print("state faces QUIRK check — all states:", list(d["arm_stats"]["state_faces"].keys()))