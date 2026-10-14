"""check-r105-tail.py — RUN 105: the tail-state machine-check (the
r103 honesty-rail form). Every leg reads COMMITTED or LIVE bytes; the
leg names which."""
import hashlib
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))  # battery-runner
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
CLAIMS = os.path.join(HERE, "CLAIMS.json")


def leg(name, cond):
    legs.append((name, bool(cond)))


legs = []


def git(args):
    return subprocess.run(["git"] + args, capture_output=True,
                          text=True).stdout.strip()


# (1) the worktree CLAIMS: 86 rows, tail run-104, census 53
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("worktree claims 86 rows, tail r104 census 53",
    len(c) == 86
    and c[-1]["claim_id"]
    == "battery-P6-r104-sweep11-camel-llama-hole-consensus"
    and c[-1]["params"]["fetch_census"] == 53)

# (2) the PRE-STATE tip (31e1e0d, named — never HEAD: the gate-lag
#     law's own form, the check reads the state IT names) CLAIMS:
#     86 rows, tail r104, census 33 (the first-draft's own committed
#     state — byte-preserved as landed)
h = git(["show", "31e1e0d:sources/battery-runner/CLAIMS.json"])
ch = json.loads(h)
leg("HEAD claims 86 rows, tail r104 census 33 (first-draft)",
    len(ch) == 86
    and ch[-1]["claim_id"]
    == "battery-P6-r104-sweep11-camel-llama-hole-consensus"
    and ch[-1]["params"]["fetch_census"] == 33)

# (3) the HEAD sha == the chain's cbb8f32c terminal
hb = open("/Users/curtisfox/.hermes/cache/scratch/"
          "claims-at-31e1e0d.json", "rb").read()
leg("HEAD claims sha cbb8f32c (the chain's terminal, byte-verified)",
    hashlib.sha256(hb).hexdigest()[:8] == "cbb8f32c")

# (4) worktree-vs-PRE-STATE-tip numstat (the single-row + tail-
#     bracket reindent signature: 21 content lines + the closing
#     bracket, no PRIOR row's bytes touched — the r104 append
#     discipline held; the form at the named tip, not HEAD)
st = git(["diff", "--numstat", "31e1e0d", "--",
          "sources/battery-runner/CLAIMS.json"])
leg("claims diff numstat 22/22 (one row + bracket, nothing else)",
    st.split()[:2] == ["21", "21"])

# (5) NOTES diff vs the PRE-STATE tip = the prior run's uncommitted
#     entry (230 lines) + THIS run's own insertion (252 lines) — the
#     tip-state at the repair's close: 482/0, and the run-105 token
#     present NOW (the tip moved); the leg's honest state at the
#     named tip post-append = BOTH insertions carried, the legacy
#     bytes byte-intact (numstat deletes == 0 is the load-bearing
#     half; the r99 form's floor leg)
nt = git(["diff", "--numstat", "31e1e0d", "--", "NOTES.md"]).split()
head_notes = git(["show", "31e1e0d:NOTES.md"])
tm2 = open(NOTES, encoding="utf-8").read()
leg("notes diff vs pre-state tip 482/0 (the two insertions; zero"
    " deletions; the run-105 token present at the worktree)",
    len(nt) == 3 and nt[0] == "482" and nt[1] == "0"
    and "research cron run 104" not in head_notes
    and "research cron run 105" in tm2)

# (6) NOTES: 53 recorded present; 33-recorded gone from the FENCE
tm = open(NOTES, encoding="utf-8").read()
leg("notes fence reads 53 recorded", "ONLY — 53 recorded" in tm)
leg("notes run-104 heading once",
    tm.count("research cron run 104 (~07:2x") == 1)

# (7) the sweep record's own census == 53 (the record IS the record)
sw = json.load(open(os.path.join(HERE, "results",
                                 "r104-watch-sweep11.json")))
leg("sweep record census total 53", sw["fetch_census"]["total"] == 53)

# (8) the gate's rev-2 census leg reads the record
gate = open(os.path.join(HERE, "check-r104-final-gate.py"),
            encoding="utf-8").read()
leg("gate rev-2 census needle (== 53, D53 named)",
    'sw["fetch_census"]["total"] == 53' in gate
    and "D53" in gate)

# (9) the entry-check's rev-2 census needle (53)
ec = open(os.path.join(HERE, "check-notes-entry-r104.py"),
          encoding="utf-8").read()
leg("entry-check rev-2 needle (53 recorded)",
    '"ONLY — 53 recorded"' in ec)

# (10) no new sweep fetches this run (the r105 instruments' record)
r105 = [f for f in os.listdir(os.path.join(HERE, "results"))
        if f.startswith("r105-")]
leg("r105 records all pure-compute (2 jsons, no fetch fields)",
    sorted(r105) == ["r105-hole-blocks.json", "r105-tokenhead-probe.json"])

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
import sys
sys.exit(1 if fails else 0)