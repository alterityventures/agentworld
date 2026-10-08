import json

p = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v10-results.json")
d = json.load(open(p))
bands = d["arm_stats"]["bands"]
q = bands["V10_Q_quirk_class"]
print("rows:", len(d["rows"]))
print("contingency:", json.dumps(d["arm_stats"].get("contingency", {})))
print("\nFB verdict:", q["fb_arm_verdict"])
print("FC verdict:", q["fc_arm_verdict"])
print("quirk_rate:", q["quirk_rate"])
print("quirk_np_rate:", q["quirk_np_rate"])
print("fb_d:", q["fb_delta_vs_bare_anchor"], "fc_d:", q["fc_delta_vs_bare_anchor"])
print("\nNP ARM:", json.dumps(q.get("np_arm"), indent=1))
print("\nstate_faces QUIRK:", json.dumps(
    {f: d["arm_stats"]["state_faces"]["QUIRK-TWIN"][f] for f in
     ("FA-content", "FB-negated", "FC-forced", "FL-legacy")}, indent=1))
if "QUIRK-NP-TWIN" in d["arm_stats"]["state_faces"]:
    print("state_faces QUIRK-NP:", json.dumps(
        {f: d["arm_stats"]["state_faces"]["QUIRK-NP-TWIN"][f] for f in
         ("FA-content", "FB-negated", "FC-forced", "FL-legacy")}, indent=1))
print("\nVERB (dose anchor):", json.dumps(
    {f: d["arm_stats"]["state_faces"]["VERB-TWIN"][f] for f in
     ("FB-negated", "FC-forced")}, indent=1))
print("\ncontent_legacy_absolute:", json.dumps(bands["content_legacy_absolute"]))
print("\ncontext_lock QUIRK:", json.dumps(bands["context_lock"].get("QUIRK-TWIN")))
rf = bands["replay_fence"]
print("\ndrifts: atwin", json.dumps(rf["A-TWIN-RPL_drift"])[:200])
print("        ia    ", json.dumps(rf.get("IA-SUBJECT_drift"))[:200])
print("        bare  ", json.dumps(rf["BARE-RPL_drift"])[:200])
print("\nconfig adapter_free_fence:", json.dumps(cfg := d["config"]["adapter_free_fence"]))
print("gated note present:", "gated_repo_contingency" in d["config"])