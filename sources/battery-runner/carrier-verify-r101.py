"""carrier-verify-r101.py — RUN 101: the LANE-SWEEP CARRIER
ATTRIBUTION record (the r95/r96 registered form; $0; read-only on
git + files).

THE EVENT: commit 05b1106 (2026-10-14 02:03:59 AEDT, author tfl,
message 'runner 101') carried NINE of this run's in-flight files as
its Added set — the tfl lane's own commit swept the then-dirty tree
(the r95/r96 lane-sweep class's live instance, the run's THIRD
recorded carrier event).

This instrument verifies, per carried file: the CARRIER-commit bytes
vs the LIVE bytes (equal = the carrier content survived intact;
differing = the divergence is THIS lane's subsequent repairs, whose
carrier = my stage commit) + stamps the class record written to
results/r101-carriers.json.
"""
import json
import os
import subprocess
import hashlib

REPO = "/Users/curtisfox/agentworld"
CARRIER = "05b1106"
FILES = [
    "sources/battery-runner/watch-sweep8-r101.py",
    "sources/battery-runner/d1-decomp-r101.py",
    "sources/battery-runner/price-sweep8-r101.py",
    "sources/battery-runner/producer-r101.py",
    "sources/battery-runner/results/r101-watch-sweep8.json",
    "sources/battery-runner/results/r101-headline.json",
    "sources/battery-runner/results/r101-d1-decomp.json",
    "sources/battery-runner/results/r101-pricing.json",
    "sources/battery-runner/results/r101-producers.json",
]

out = {"run": 101,
       "carrier_commit": CARRIER,
       "carrier_message": "runner 101",
       "carrier_author": "tfl <thingsforgottenlost@proton.me>",
       "carrier_time": "2026-10-14T02:03:59+11:00",
       "run_claim_time": "2026-10-14T01:38:21+11:00",
       "class": ("the r95/r96 lane-sweep class live: the tfl lane's "
                 "commit swept the RUN'S in-flight files (everything "
                 "dirty at 02:03:59 — the sweep instruments + their "
                 "single-generation jsons; the corpus/entry/repair "
                 "surface postdates the carrier)"),
       "recovery_edge": ("the 79h provider tear ended ~01:3x; BOTH "
                         "lanes' queued fires released in the same "
                         "window (mine claimed 01:38, tfl's committed "
                         "02:03) — the RECOVERY-EDGE COLLISION CLASS "
                         "[mine, registered]: tears end at collision "
                         "windows; whatever is dirty at the shared "
                         "tree gets swept by whichever lane commits "
                         "first"),
       "files": []}

for f in FILES:
    c = subprocess.run(["git", "-C", REPO, "show",
                        "%s:%s" % (CARRIER, f)],
                       capture_output=True).stdout
    live = open(os.path.join(REPO, f), "rb").read()
    out["files"].append({
        "path": f,
        "carrier_sha": hashlib.sha256(c).hexdigest()[:12],
        "live_sha": hashlib.sha256(live).hexdigest()[:12],
        "carrier_eq_live": c == live,
        "live_len": len(live), "carrier_len": len(c),
    })

# the carrier commit's FULL file set (the sweep's other files?)
ls = subprocess.run(["git", "-C", REPO, "show", "--name-status",
                     "--format=", CARRIER],
                    capture_output=True, text=True).stdout
out["carrier_full_fileset"] = [l for l in ls.splitlines() if l.strip()]
out["carrier_carried_only"] = (len(out["carrier_full_fileset"])
                               == len(FILES))
OUT = os.path.join(REPO, "sources", "battery-runner", "results",
                   "r101-carriers.json")
with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out["files"], indent=1))
print("carrier full fileset n:",
      len(out["carrier_full_fileset"]),
      "| == my nine:", out["carrier_carried_only"])
print("written:", OUT)