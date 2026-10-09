"""fetch-r87-version-decomposition.py — RUN 87: the FENCE-DRIFT
decomposition, level 2: the cross-VERSION comparison (v13's committed
fence stats vs v14's fresh fence stats) + the installed-version
diffs. The v13 results file committed the SAME fence class FOUR fires
back — its drift numbers ARE the 2026-10-11 wheel family's. Plus the
A-TWIN's FB c1 tie row's history (the run-83 tie-membrane datum:
A=B=-99.5? — the class' own rows) — the tie row's flip = the family's
signature, not an accident.
"""
import json

HERE = ("/Users/curtisfox/agentworld/sources/battery-runner/results")
v13 = json.load(open(HERE + "/battery-exec-2-stage2-p6-v13-results.json"))
v12 = json.load(open(HERE + "/battery-exec-2-stage2-p6-v12-results.json"))
v14d = json.load(open(HERE + "/v14-fence-diagnostics.json"))

for name, d in (("v12", v12), ("v13", v13)):
    fence = d["arm_stats"]["bands"].get("V13_T0_replay_fence"
                                        if name == "v13"
                                        else "V12_T0_replay_fence", {})
    dr = fence.get("A-TWIN-RPL_drift", {})
    rep = fence.get("A-TWIN-RPL", {})
    print(f"{name}: atwin intersection={rep.get('intersection')} "
          f"new_unique={rep.get('new_unique')} "
          f"drift_mean={dr.get('mean_abs_drift')} "
          f"max={dr.get('max_abs_drift')} flips={dr.get('choice_flips')}")
    bdr = fence.get("BARE-RPL_drift", {})
    print(f"{name}: bare drift_mean={bdr.get('mean_abs_drift')} "
          f"flips={bdr.get('choice_flips')}")

# the A-TWIN FB c1 tie row across v12/v13 fire + v14
for name, d in (("v12", v12), ("v13", v13)):
    for r in d["rows"]:
        if r["cell"].endswith("A-TWIN-RPL") and \
                r["item_id"].endswith("FB-negated-c1-flipped"):
            print(f"{name} FB-c1-flip: choice={r['choice']} "
                  f"scores={json.dumps(r['scores'])}")
for fr in v14d.get("atwin_rpl_score_dicts", []):
    if fr["item_id"].endswith("FB-negated-c1-flipped"):
        print(f"v14 FB-c1-flip: choice={fr['choice']} "
              f"scores={json.dumps(fr['scores'])}")

# v13's own config pins (the image provenance record)
cfg = v13.get("config", {})
print("v13 spec_frozen_at:", cfg.get("spec_frozen_at"))

# the v14 fence's OWN run: which GPU/host? (the console's log carries
# the run URL; the fence stats carry the numbers)
print("v14 atwin intersection=",
      v14d["atwin_replay"]["intersection"],
      "new_unique=", v14d["atwin_replay"]["new_unique"])
print("v14 atwin drift_mean=",
      round(v14d["atwin_drift"]["mean_abs_drift"], 4),
      "max=", v14d["atwin_drift"]["max_abs_drift"],
      "flips=", v14d["atwin_drift"]["choice_flips"])