#!/opt/homebrew/bin/python3.14
"""sweep3-fix2.py — anomaly follow-ups for run 65's watch probes:
1. Macar REAL repo = safety-research/introspection-mechanisms (run-58's own
   probe record) — re-probe THAT, not uzaymacar/.
2. TransluceAI org count: run-64 recorded 18 repos; today's API returned 15.
   Dump today's names, diff against the recorded list, write
   ~/agentworld/sources/harness-probe/sweep-2026-10/transluce-repos-2026-10-08.json
   as the new baseline (run-64's 18-repo scan JSON was NOT on disk —
   counted in-run only; this run starts the on-disk census series).
"""
import json
import time
import urllib.request

BASE = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
UA = "agentworld-research/0.1"


def get_json(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


out = {}

# 1. Macar REAL repo
try:
    d = get_json("https://api.github.com/repos/safety-research/introspection-mechanisms")
    out["macar_real_repo"] = {
        "full_name": d.get("full_name"), "created_at": d.get("created_at"),
        "pushed_at": d.get("pushed_at"), "size_kb": d.get("size"),
        "language": d.get("language"),
    }
except Exception as exc:  # noqa: BLE001
    out["macar_real_repo"] = {"error": repr(exc)}
time.sleep(2.0)

# 2. TransluceAI census
try:
    d = get_json("https://api.github.com/orgs/TransluceAI/repos?per_page=100")
    today = sorted(r.get("name", "") for r in d)
    out["transluceai_today"] = {"n_repos": len(d), "names": today}
    out["transluceai_pushed"] = {r.get("name"): r.get("pushed_at") for r in d}
except Exception as exc:  # noqa: BLE001
    out["transluceai_today"] = {"error": repr(exc)}

# 3. run-64's recorded names (from the pin) for the diff
run64_recorded = {"docent", "observatory", "introspective-interp", "user-awareness",
                  "circuits", "inspect_ai", "evals", "tau2-bench", "WeirdChat",
                  "jailbreaking-frontier-models"}
today = set(out.get("transluceai_today", {}).get("names", []))
out["run64_pin_recorded_present_in_today"] = sorted(run64_recorded & today)
out["run64_pin_recorded_missing_today"] = sorted(run64_recorded - today)

Path_out = BASE + "/transluce-repos-2026-10-08.json"
with open(Path_out, "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))