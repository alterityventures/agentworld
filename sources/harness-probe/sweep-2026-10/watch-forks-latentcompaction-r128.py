"""watch-forks-latentcompaction-r128.py — RUN 128: the latent-compaction
fork watch (the r127 handoff's queue-item 5a: the third-altitude
falsifier = a fork piping selection.py's per-entry importance scores
into a generate path — one import away from the wire the bet prices).
Captures: (1) the repo's fork + star state; (2) any fork with activity
(pushed_at past the fork point). All captures persisted; declared
public fetches."""
import json
import os
import urllib.request

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/"
       "sweep-2026-10/gh-forkwatch-latentcompaction-r128.json")
REPO = "THUNLP/latent-compaction"

out = {"repo": REPO, "fetched": "run-128", "legs": {}}
err_all = None

# leg 1: the canonical repo's network/fork state
try:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}",
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "agentworld-research-watch"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        repo = json.load(resp)
    out["legs"]["canonical"] = {
        "full_name": repo.get("full_name"),
        "pushed_at": repo.get("pushed_at"),
        "stars": repo.get("stargazers_count"),
        "forks_count": repo.get("forks_count"),
        "open_issues": repo.get("open_issues_count"),
        "default_branch": repo.get("default_branch"),
    }
except Exception as e:
    err_all = repr(e)[:200]
    out["legs"]["canonical"] = {"err": err_all}

# leg 2: the forks list (any fork = any activity past the fork point)
try:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/forks?per_page=100",
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "agentworld-research-watch"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        forks = json.load(resp)
    out["legs"]["forks"] = {
        "n": len(forks),
        "members": [{"full_name": f.get("full_name"),
                     "pushed_at": f.get("pushed_at"),
                     "created_at": f.get("created_at")}
                    for f in forks],
    }
except Exception as e:
    out["legs"]["forks"] = {"err": repr(e)[:200]}

out["declared_fetches"] = 2
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("fork watch captured ->", OUT)
print("canonical:", json.dumps(out["legs"].get("canonical", {}), indent=1))
forks_leg = out["legs"].get("forks", {})
print("forks:", forks_leg.get("n"), "err:", forks_leg.get("err"))
for m in forks_leg.get("members", []):
    print("  fork:", m)